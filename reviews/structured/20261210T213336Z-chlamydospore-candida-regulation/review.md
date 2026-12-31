# Representative Candida regulation of fungal chlamydospore development

- Review: 20261210T213336Z-chlamydospore-candida-regulation
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T20:55:01Z
- Finished UTC: 2026-12-10T21:33:36Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Primary perturbations support a bounded Rme1-centered regulatory graph and a condition-dependent Nrg1 repression branch. Native references, RNA effects, epistasis, promoter reporters and morphology remain explicitly distinct.

## Scope And Provenance

All six nodes and five edges, four native protein examples, revised source-access notes and the mechanism discussion.

Selection: The record lacked a graph and deferred perturbation, supplemental strain identity and protein-reference review.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c5b7a8d10d75ec4f1d2230feb9e764113258f703.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000658 | data/traits/morphology/fungal_chlamydospore_formation.yaml | maintained | fungal chlamydospore formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-graphs | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-graph-protein-taxa | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-predicate-domains | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-snippets | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-uniprot | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| ground-nodes | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| ground-predicates | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-proposals | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| check-biolink-coverage | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| gen-pages | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| gen-priority-dashboard | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| gen-discussions-data | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| validate-history | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| validate-products | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| audit-writers | passed | True | traitmech:000658 | Maintained command passed; structural checks do not establish scientific completeness. Discussion generation used the pinned shared-tool revision. |
| Full repository QC | passed | True | traitmech:000658 | Full QC passed on the same committed source revision inspected for this review. |
| Committed review inputs | passed | True | traitmech:000658 | Inspected input hashes match committed blobs. Only the chlamydospore trait changed in this source commit. |
| Source and isolated graph checks | passed | True | traitmech:000658 | Twelve new excerpts match preserved sources. Selected original figures and all supplementary strain-table cell values were inspected. Schema, graph, predicate, snippet, native protein and grounding checks passed; applied record matches the guarded preview. |

## Scientific And Domain Assessments

### Edge0: Rme1 contributes to development

graph: supported. Targets: traitmech:000658.

Main Figures2 and4 compare inducible expression and deletion in BWP17-derived and separate CEC2018 backgrounds. Supplementary Data1 resolves CEC4694 as the uracil-restored derivative of CEC4411. Morphology, marker localization and expression support a conditional genetic contribution. Csp1-GFP is a protein fusion and PGA55-promoter GFP is a transcriptional reporter; neither proves that the marker executes wall synthesis. The 37C exception is data not shown, and no universal fungal necessity or sufficiency is asserted.

### Edge1: Sfl1 positively regulates the Rme1 branch

graph: supported. Targets: traitmech:000658.

Supplementary Figure7A shows reduced RME1 RNA after SFL1 deletion in SC5314 and CEC2018; overexpression lacks a clear reciprocal increase. Main Figure6 supports developmental effects. Supplementary Figure6A supports ordering through reciprocal expression tests, while the strain table identifies its distinct SN76-derived backgrounds. The edge is genetic expression regulation, not direct promoter binding, physical interaction or measured Rme1 protein abundance.

### Edge2: Ndt80 negatively regulates the Rme1 branch

graph: supported. Targets: traitmech:000658.

Supplementary Figure7B shows reduced RME1 RNA with NDT80 overexpression in both backgrounds; deletion does not consistently produce the inverse RNA effect. Main Figure6 and Supplementary Figure6B support developmental effects and RME1 dependence. The double-mutant lineage is SN76-derived, not an isogenic reconstruction of every main panel. Family identity does not imply that all NDT80-family proteins repress this process.

### Edge3: conditional Nrg1 repression

graph: supported. Targets: traitmech:000658.

Staib2005 Figures3-6 supply controlled-expression comparisons: induced CaNRG1 suppresses formation in C. dubliniensis derivatives while induced GFP controls retain it; CaPDE2 reduces filamentation without suppressing chlamydospores. Promoter swaps and inducible CdNRG1 support expression-context dependence. Figure9 adds the CAI4-derived MMC3 deletion phenotype without an inspected add-back. Bottcher2016 Table2 and Figures5/7 add nutrient and light contrasts, retaining background differences and exceptions where combined nutrients still suppress the deletion strain. Figure8 GFP is a promoter reporter, not native Nrg1 abundance. No direct target or Nrg1-to-RME1 edge is claimed.

### Edge4: development realizes the trait

graph: supported. Targets: traitmech:000658.

Main Figure2 combines characteristic enlarged cells, Csp1 fusion and PGA55-promoter signals with lipid/chitosan staining; the marker and morphology endpoints support the represented chlamydospore outcome. Formation does not establish survival, dormancy, infectivity or later germination. The broader formation-site-neutral fungal definition and natural-isolate example remain intact.

### Four taxon-paired references and whole-protein identities

grounding: supported. Targets: traitmech:000658.

The native SC5314 records are Q59WD1 Rme1 (507 residues,119/1), Q5A287 Sfl1 (805,132/2), Q5ACU9 Ndt80 (504,125/1) and Q5A0E5 Nrg1 (310,136/1), taxon237561/proteomeUP000000559. All507 Rme1 residues in Supplementary Figure3 match Q59WD1; the separately inspected native proteome supports the unreviewed entry. The 2005 Methods identifies SC5314 CaNRG1 and ORF19.7150, preserving donor versus heterologous host. IPR052605 is a family; IPR013087 and IPR000232 are domains and are not whole-protein groundings. Native reference identity does not resequence experimental stocks or CEC2018 alleles.

### Representative mechanism and retained gaps

scope: supported. Targets: traitmech:000658.

The graph separates gene perturbation, RNA measurements, promoter-driven GFP, ChIP association and protein fusion localization. Positive feedback is contextual evidence rather than a complete molecular model. Supplementary Figure5 contains a caption/plot label discrepancy that is not propagated. SN76, BWP17, SC5314, CEC2018, CAI4 and heterologous host experiments remain distinguished. No universal environmental sensor, direct DNA binding, wall-building reaction, TOR/cAMP mechanism or additional fungal lineage is inferred.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41467-020-20010-9; https://pmc.ncbi.nlm.nih.gov/articles/PMC7718266/ | supports | Full extracted main text, Methods and captions read. All six main figures, supplementary figures1-8 and Supplementary Data1 strain cells inspected as separate originals.; Original PMC article HTML |
| source-2 | doi:10.3389/fmicb.2016.01697; https://pmc.ncbi.nlm.nih.gov/articles/PMC5081361/ | supports | Full extracted main text, Methods and captions read. Both embedded tables read; original Figures5 and7 inspected. Other actual panels and supplements not inspected in this cycle.; Original PMC article HTML |
| source-3 | source:pmc:41467_2020_20010_Fig1_HTML; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/233b/7718266/b8344283f423/41467_2020_20010_Fig1_HTML.jpg | supports | All panels visually inspected with primary main text, caption and Methods. 2020 main figure 1.; Original PMC-hosted published figure JPEG |
| source-4 | source:pmc:41467_2020_20010_Fig2_HTML; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/233b/7718266/afe56b79a121/41467_2020_20010_Fig2_HTML.jpg | supports | All panels visually inspected with primary main text, caption and Methods. 2020 main figure 2.; Original PMC-hosted published figure JPEG |
| source-5 | source:pmc:41467_2020_20010_Fig3_HTML; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/233b/7718266/844eb33ee6c2/41467_2020_20010_Fig3_HTML.jpg | supports | All panels visually inspected with primary main text, caption and Methods. 2020 main figure 3.; Original PMC-hosted published figure JPEG |
| source-6 | source:pmc:41467_2020_20010_Fig4_HTML; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/233b/7718266/1e3f11cb4d19/41467_2020_20010_Fig4_HTML.jpg | supports | All panels visually inspected with primary main text, caption and Methods. 2020 main figure 4.; Original PMC-hosted published figure JPEG |
| source-7 | source:pmc:41467_2020_20010_Fig5_HTML; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/233b/7718266/1539449bf2ab/41467_2020_20010_Fig5_HTML.jpg | supports | All panels visually inspected with primary main text, caption and Methods. 2020 main figure 5.; Original PMC-hosted published figure JPEG |
| source-8 | source:pmc:41467_2020_20010_Fig6_HTML; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/233b/7718266/ba8266a22baa/41467_2020_20010_Fig6_HTML.jpg | supports | All panels visually inspected with primary main text, caption and Methods. 2020 main figure 6.; Original PMC-hosted published figure JPEG |
| source-9 | source:pmc:fmicb-07-01697-g0005; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9841/5081361/dae8abbf3d7d/fmicb-07-01697-g0005.jpg | supports | All panels visually inspected with primary main text, caption and Methods. 2016 Figure5; other original 2016 figures not inspected in this cycle.; Original PMC-hosted published figure JPEG |
| source-10 | source:pmc:fmicb-07-01697-g0007; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9841/5081361/bb88d253362b/fmicb-07-01697-g0007.jpg | supports | All panels visually inspected with primary main text, caption and Methods. 2016 Figure7; other original 2016 figures not inspected in this cycle.; Original PMC-hosted published figure JPEG |
| source-11 | source:interpro:IPR052605-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR052605/ | context_only | Native accession, name, type and member annotations inspected. IPR052605 is a family; its unchecked automated functional description is not used as experimental evidence. IPR013087 and IPR000232 are domains rather than exact whole-protein identities.; Original native provider JSON |
| source-12 | source:interpro:IPR013087-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013087/ | context_only | Native accession, name, type and member annotations inspected. IPR052605 is a family; its unchecked automated functional description is not used as experimental evidence. IPR013087 and IPR000232 are domains rather than exact whole-protein identities.; Original native provider JSON |
| source-13 | source:interpro:IPR000232-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000232/ | context_only | Native accession, name, type and member annotations inspected. IPR052605 is a family; its unchecked automated functional description is not used as experimental evidence. IPR013087 and IPR000232 are domains rather than exact whole-protein identities.; Original native provider JSON |
| source-14 | source:uniprot:UP000000559-json; https://rest.uniprot.org/proteomes/UP000000559.json | context_only | Reference proteome identity, SC5314 taxon, chromosome accessions and assembly inspected, supporting the unreviewed Rme1 reference.; Original native provider JSON |
| source-15 | source:uniprot:chlamydospore-regulators-species-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28gene_exact%3ARME1+OR+gene_exact%3ASFL1+OR+gene_exact%3ANDT80+OR+gene_exact%3ACSP1+OR+gene_exact%3APGA55+OR+gene_exact%3ANRG1%29+AND+organism_name%3A%22Candida+albicans%22&amp;format=json&amp;size=500 | context_only | Selected native entry identities, genes, loci, reference taxa, proteome links and versions inspected; identity evidence, not independent perturbation evidence.; Original native provider JSON |
| source-16 | source:europepmc:PMC7718266-supplementary-archive; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7718266/supplementaryFiles | context_only | Archive members inventoried. Selected supplementary PDF and strain XLSX extracted unchanged and inspected; other workbooks, source-data files and peer-review materials were not individually adjudicated.; Original Europe PMC supplementary archive |
| source-17 | source:pmc:41467_2020_20010_MOESM1_ESM; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7718266/supplementaryFiles | supports | All10 pages of text read; pages1-8 containing supplementary figures1-8 visually inspected. Marker, epistasis, RNA, reference-sequence and feedback limits assessed in their reported strain contexts.; Original supplementary PDF extracted unchanged from Europe PMC ZIP |
| source-18 | source:pmc:41467_2020_20010_MOESM4_ESM; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7718266/supplementaryFiles | supports | All84 addressed rows of the single visible TableS1 strain sheet inspected through source XML values. No workbook editing; no claim of visual layout review. Strain ancestry and construct distinctions checked.; Original supplementary XLSX extracted unchanged from Europe PMC ZIP |
| source-19 | doi:10.1111/j.1365-2958.2004.04414.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1365-2958.2004.04414.x | supports | All16 pages of text, Figures3-9 and Table1 inspected. Figures1-2 captions/text read but not visually inspected. Controlled-expression, promoter, deletion and donor/host evidence; no exact insert resequencing or deletion add-back asserted.; Original licensed Wiley TDM PDF |

## Limits And Additional Notes

- Representative Candida genetic mechanism and author self-review, not independent sign-off or corpus completion.
- The full2020 main text, Methods, all six main figures, supplementary figures1-8 and all84 addressed strain-table rows were inspected. Raw GEO data and other supplementary workbooks were not individually adjudicated.
- The full2016 main text, Methods, Tables1-2 and original Figures5/7 were inspected in this cycle. Other actual figures and supplements were not renewed; the retained Figure1 note belongs to earlier curation.
- All16 pages of the licensed2005 paper were read and Figures3-9/Table1 visually inspected. Figures1-2 were read through captions/text but not visually inspected. The licensed original remains outside Git.
- Downstream wall chemistry, direct regulatory targets, environmental sensing and mechanisms in other fungal lineages remain open. No engineered stock becomes a natural canonical example; PROPOSED mapping status is preserved.
- Nineteen originals have verified content hashes and durable registrations. Publication status comes from the actual captured receipts; pending does not mean shared.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T213336Z-chlamydospore-candida-regulation
kind: record
repository: culturebotai/TraitMech
title: Representative Candida regulation of fungal chlamydospore development
started_at: '2026-12-10T20:55:01Z'
finished_at: '2026-12-10T21:33:36Z'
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
summary: Primary perturbations support a bounded Rme1-centered regulatory graph and
  a condition-dependent Nrg1 repression branch. Native references, RNA effects, epistasis,
  promoter reporters and morphology remain explicitly distinct.
source:
  git_revision: c5b7a8d10d75ec4f1d2230feb9e764113258f703
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 02716a02ab399943265efaae4c1fde3a443cc9d2f340bdcda455a29fc677ff3a
    role: context
  - path: app/dashboard/priority.json
    sha256: e3e28323c62588fd3451aa7bf52804fef78ef30f101fb03022e37c0676868a76
    role: context
  - path: app/discussions/data.js
    sha256: bba7b97199793d11b4e8b441c99def48c54c090409d468f4dff789ad0f4145d6
    role: context
  - path: data/traits/morphology/fungal_chlamydospore_formation.yaml
    sha256: 445ff5d53c768d3455691ee89f792b9f5a7b17492dff2d065fa671aa5b879665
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
  - path: history/records/fungal_chlamydospore_formation/2026-12-10T211936Z-codex-e5b677.yaml
    sha256: 9c1b73882b3845638e4cb2ec47fdc414dd7bd85f0e913ad895a7c46be0216ce8
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 98e6c47499c4bcd18d48443e4c0e27877b3c8e97f8bac081e0f6196119c1a63e
    role: context
  - path: pages/traits/morphology/fungal_chlamydospore_formation.html
    sha256: 9c9cac4a13bb84a25a36df74e329358fd84cfa0fd4816284207eeb492aaf30a8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: af5a7267ac3785388c41ecebc0ce9e9b904ab5f419aa3a84a3cd4e59b00878af
    role: context
  - path: research/chlamydospore-causal-curation-2026-12-10.md
    sha256: 3cd541a3ec82d47b42276e6431abdf8dd81a2f689ec47c69ef95bb345725af31
    role: context
  - path: research/chlamydospore-causal-sources-2026-12-10.json
    sha256: 13e3aa59af9e7f30728660a5a6aa5d2a9550e4121232bf22747dbe2a584ed104
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000658
  path: data/traits/morphology/fungal_chlamydospore_formation.yaml
  label: fungal chlamydospore formation
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/fungal_chlamydospore_formation.yaml
    role: authoritative trait record
scope:
  description: All six nodes and five edges, four native protein examples, revised
    source-access notes and the mechanism discussion.
  selection: The record lacked a graph and deferred perturbation, supplemental strain
    identity and protein-reference review.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000658
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Original definition, hierarchy, natural Candida dubliniensis example,
      first discussion and other record evidence
    reason: Preserved rather than re-adjudicated; only the 2020 source-access note
      and mechanism discussion were updated.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
  command: just audit-uniprot --merge-existing --accession Q59WD1 --accession Q5A287
    --accession Q5ACU9 --accession Q5A0E5
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; structural checks do not establish scientific
    completeness. Discussion generation used the pinned shared-tool revision.
  target_ids:
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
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
  - traitmech:000658
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: Committed review inputs
  status: passed
  required: true
  summary: Inspected input hashes match committed blobs. Only the chlamydospore trait
    changed in this source commit.
  target_ids:
  - traitmech:000658
  command: uv run python .temp/causal-20261210/inspect_chlamydospore_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Source and isolated graph checks
  status: passed
  required: true
  summary: Twelve new excerpts match preserved sources. Selected original figures
    and all supplementary strain-table cell values were inspected. Schema, graph,
    predicate, snippet, native protein and grounding checks passed; applied record
    matches the guarded preview.
  target_ids:
  - traitmech:000658
  command: uv run python .temp/causal-20261210/check_chlamydospore_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s41467-020-20010-9
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7718266/
  accessed_at: '2026-12-10T20:56:28Z'
  support: supports
  summary: Full extracted main text, Methods and captions read. All six main figures,
    supplementary figures1-8 and Supplementary Data1 strain cells inspected as separate
    originals.; Original PMC article HTML
  snapshot_sha256: f8d885c357ba0549feb6eb90964d17493481db774314cb7ea345480826d67354
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.3389/fmicb.2016.01697
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5081361/
  accessed_at: '2026-12-10T20:56:28Z'
  support: supports
  summary: Full extracted main text, Methods and captions read. Both embedded tables
    read; original Figures5 and7 inspected. Other actual panels and supplements not
    inspected in this cycle.; Original PMC article HTML
  snapshot_sha256: 83e625044db919db83f4211cece10bffe12a4fd92b6ca399366ac2a118d816a3
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:41467_2020_20010_Fig1_HTML
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/233b/7718266/b8344283f423/41467_2020_20010_Fig1_HTML.jpg
  accessed_at: '2026-12-10T20:59:57Z'
  support: supports
  summary: All panels visually inspected with primary main text, caption and Methods.
    2020 main figure 1.; Original PMC-hosted published figure JPEG
  snapshot_sha256: 22caa9575fdf924c66dd2143fbbd41656b9e6ce6102b202a78aaaa8ffdd54d55
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:41467_2020_20010_Fig2_HTML
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/233b/7718266/afe56b79a121/41467_2020_20010_Fig2_HTML.jpg
  accessed_at: '2026-12-10T20:59:57Z'
  support: supports
  summary: All panels visually inspected with primary main text, caption and Methods.
    2020 main figure 2.; Original PMC-hosted published figure JPEG
  snapshot_sha256: 05e47a8bae05ba49f31330ce5ccd1e0a458a738de568d2de0c50bf6a6a66c33d
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:41467_2020_20010_Fig3_HTML
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/233b/7718266/844eb33ee6c2/41467_2020_20010_Fig3_HTML.jpg
  accessed_at: '2026-12-10T20:59:57Z'
  support: supports
  summary: All panels visually inspected with primary main text, caption and Methods.
    2020 main figure 3.; Original PMC-hosted published figure JPEG
  snapshot_sha256: a6b60f5038874ad7291e345545e933fb870c5e526182044f4987940f6dc16922
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:41467_2020_20010_Fig4_HTML
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/233b/7718266/1e3f11cb4d19/41467_2020_20010_Fig4_HTML.jpg
  accessed_at: '2026-12-10T20:59:58Z'
  support: supports
  summary: All panels visually inspected with primary main text, caption and Methods.
    2020 main figure 4.; Original PMC-hosted published figure JPEG
  snapshot_sha256: e633dcc572641560b5bc38cac493ce1bd9d56a0c6c72ebeb601c443984398d20
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:41467_2020_20010_Fig5_HTML
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/233b/7718266/1539449bf2ab/41467_2020_20010_Fig5_HTML.jpg
  accessed_at: '2026-12-10T20:59:58Z'
  support: supports
  summary: All panels visually inspected with primary main text, caption and Methods.
    2020 main figure 5.; Original PMC-hosted published figure JPEG
  snapshot_sha256: 5c786bcf0ac523f5887cbce5ebacc25ef5082095ea877dacde47a581fe60a764
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:41467_2020_20010_Fig6_HTML
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/233b/7718266/ba8266a22baa/41467_2020_20010_Fig6_HTML.jpg
  accessed_at: '2026-12-10T20:59:59Z'
  support: supports
  summary: All panels visually inspected with primary main text, caption and Methods.
    2020 main figure 6.; Original PMC-hosted published figure JPEG
  snapshot_sha256: a4cfd1c7a575a93592f0a3affeed0b56a9fe582f49b27bfa28c724a515b7667f
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:fmicb-07-01697-g0005
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9841/5081361/dae8abbf3d7d/fmicb-07-01697-g0005.jpg
  accessed_at: '2026-12-10T21:11:30Z'
  support: supports
  summary: All panels visually inspected with primary main text, caption and Methods.
    2016 Figure5; other original 2016 figures not inspected in this cycle.; Original
    PMC-hosted published figure JPEG
  snapshot_sha256: 69b112ca2426c1546bf391c847ef4dec7b7647b84e3639813d80344c9e5fa2fe
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:fmicb-07-01697-g0007
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9841/5081361/bb88d253362b/fmicb-07-01697-g0007.jpg
  accessed_at: '2026-12-10T21:11:31Z'
  support: supports
  summary: All panels visually inspected with primary main text, caption and Methods.
    2016 Figure7; other original 2016 figures not inspected in this cycle.; Original
    PMC-hosted published figure JPEG
  snapshot_sha256: c758a9de4974a22b3a2946252eeec53b3f9e045a6024f136792af4c53bf30647
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR052605-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR052605/
  accessed_at: '2026-12-10T21:11:32Z'
  support: context_only
  summary: Native accession, name, type and member annotations inspected. IPR052605
    is a family; its unchecked automated functional description is not used as experimental
    evidence. IPR013087 and IPR000232 are domains rather than exact whole-protein
    identities.; Original native provider JSON
  snapshot_sha256: 430e7bfa923ea62e4463db4075ec54d7e21f791b911118b3c4379ee6d9bf3b3e
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR013087-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013087/
  accessed_at: '2026-12-10T21:11:32Z'
  support: context_only
  summary: Native accession, name, type and member annotations inspected. IPR052605
    is a family; its unchecked automated functional description is not used as experimental
    evidence. IPR013087 and IPR000232 are domains rather than exact whole-protein
    identities.; Original native provider JSON
  snapshot_sha256: 5539a7cca74ffa74d026c2c793a3ca590465652fd69af52f83d1d4f1859dbce8
- evidence_id: source-13
  kind: database
  reference: source:interpro:IPR000232-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000232/
  accessed_at: '2026-12-10T21:11:33Z'
  support: context_only
  summary: Native accession, name, type and member annotations inspected. IPR052605
    is a family; its unchecked automated functional description is not used as experimental
    evidence. IPR013087 and IPR000232 are domains rather than exact whole-protein
    identities.; Original native provider JSON
  snapshot_sha256: 7b092a81dcca5823e26a185f753c175e35d9c0d525a4cab19877e4ccc0e873bc
- evidence_id: source-14
  kind: database
  reference: source:uniprot:UP000000559-json
  locator: https://rest.uniprot.org/proteomes/UP000000559.json
  accessed_at: '2026-12-10T21:11:34Z'
  support: context_only
  summary: Reference proteome identity, SC5314 taxon, chromosome accessions and assembly
    inspected, supporting the unreviewed Rme1 reference.; Original native provider
    JSON
  snapshot_sha256: 81f4644377fa52b13994f262b79ed8ae65bc6894bf9cde63887fa7994f0b39c6
- evidence_id: source-15
  kind: database
  reference: source:uniprot:chlamydospore-regulators-species-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28gene_exact%3ARME1+OR+gene_exact%3ASFL1+OR+gene_exact%3ANDT80+OR+gene_exact%3ACSP1+OR+gene_exact%3APGA55+OR+gene_exact%3ANRG1%29+AND+organism_name%3A%22Candida+albicans%22&format=json&size=500
  accessed_at: '2026-12-10T21:00:36Z'
  support: context_only
  summary: Selected native entry identities, genes, loci, reference taxa, proteome
    links and versions inspected; identity evidence, not independent perturbation
    evidence.; Original native provider JSON
  snapshot_sha256: e221f2c1e2fc0c20c14415283c022a60ec2fdb10e7fc8bb37075afda56d60a5e
- evidence_id: source-16
  kind: primary_source
  reference: source:europepmc:PMC7718266-supplementary-archive
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7718266/supplementaryFiles
  accessed_at: '2026-12-10T21:04:10Z'
  support: context_only
  summary: Archive members inventoried. Selected supplementary PDF and strain XLSX
    extracted unchanged and inspected; other workbooks, source-data files and peer-review
    materials were not individually adjudicated.; Original Europe PMC supplementary
    archive
  snapshot_sha256: e1142936105cdba31c6ec2874c5338f86d14e3e35b4c5d2e9cf546f7b6de23d5
- evidence_id: source-17
  kind: primary_source
  reference: source:pmc:41467_2020_20010_MOESM1_ESM
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7718266/supplementaryFiles
  accessed_at: '2026-12-10T21:04:10Z'
  support: supports
  summary: All10 pages of text read; pages1-8 containing supplementary figures1-8
    visually inspected. Marker, epistasis, RNA, reference-sequence and feedback limits
    assessed in their reported strain contexts.; Original supplementary PDF extracted
    unchanged from Europe PMC ZIP
  snapshot_sha256: 9772760747eadc752d7f8ac7058fb7368b4bc10ddfc3290bf0dc15338d43f1ab
- evidence_id: source-18
  kind: primary_source
  reference: source:pmc:41467_2020_20010_MOESM4_ESM
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7718266/supplementaryFiles
  accessed_at: '2026-12-10T21:04:10Z'
  support: supports
  summary: All84 addressed rows of the single visible TableS1 strain sheet inspected
    through source XML values. No workbook editing; no claim of visual layout review.
    Strain ancestry and construct distinctions checked.; Original supplementary XLSX
    extracted unchanged from Europe PMC ZIP
  snapshot_sha256: c52ea72643eee3dbacb83426df1cd57dab1b0463832c236823fa69cfc8c368e5
- evidence_id: source-19
  kind: primary_source
  reference: doi:10.1111/j.1365-2958.2004.04414.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1365-2958.2004.04414.x
  accessed_at: '2026-12-10T21:15:32Z'
  support: supports
  summary: All16 pages of text, Figures3-9 and Table1 inspected. Figures1-2 captions/text
    read but not visually inspected. Controlled-expression, promoter, deletion and
    donor/host evidence; no exact insert resequencing or deletion add-back asserted.;
    Original licensed Wiley TDM PDF
  snapshot_sha256: dc93ed448b4055c3aef56805b050c2f6bf72c5e13bc5127124675af5bfec9a03
assessments:
- assessment_id: rme1-contribution
  area: graph
  topic: 'Edge0: Rme1 contributes to development'
  outcome: supported
  summary: Main Figures2 and4 compare inducible expression and deletion in BWP17-derived
    and separate CEC2018 backgrounds. Supplementary Data1 resolves CEC4694 as the
    uracil-restored derivative of CEC4411. Morphology, marker localization and expression
    support a conditional genetic contribution. Csp1-GFP is a protein fusion and PGA55-promoter
    GFP is a transcriptional reporter; neither proves that the marker executes wall
    synthesis. The 37C exception is data not shown, and no universal fungal necessity
    or sufficiency is asserted.
  target_ids:
  - traitmech:000658
  evidence_ids:
  - source-1
  - source-17
  - source-18
  - source-4
  - source-6
- assessment_id: sfl1-regulation
  area: graph
  topic: 'Edge1: Sfl1 positively regulates the Rme1 branch'
  outcome: supported
  summary: Supplementary Figure7A shows reduced RME1 RNA after SFL1 deletion in SC5314
    and CEC2018; overexpression lacks a clear reciprocal increase. Main Figure6 supports
    developmental effects. Supplementary Figure6A supports ordering through reciprocal
    expression tests, while the strain table identifies its distinct SN76-derived
    backgrounds. The edge is genetic expression regulation, not direct promoter binding,
    physical interaction or measured Rme1 protein abundance.
  target_ids:
  - traitmech:000658
  evidence_ids:
  - source-1
  - source-17
  - source-18
  - source-8
- assessment_id: ndt80-regulation
  area: graph
  topic: 'Edge2: Ndt80 negatively regulates the Rme1 branch'
  outcome: supported
  summary: Supplementary Figure7B shows reduced RME1 RNA with NDT80 overexpression
    in both backgrounds; deletion does not consistently produce the inverse RNA effect.
    Main Figure6 and Supplementary Figure6B support developmental effects and RME1
    dependence. The double-mutant lineage is SN76-derived, not an isogenic reconstruction
    of every main panel. Family identity does not imply that all NDT80-family proteins
    repress this process.
  target_ids:
  - traitmech:000658
  evidence_ids:
  - source-1
  - source-17
  - source-18
  - source-8
- assessment_id: nrg1-repression
  area: graph
  topic: 'Edge3: conditional Nrg1 repression'
  outcome: supported
  summary: 'Staib2005 Figures3-6 supply controlled-expression comparisons: induced
    CaNRG1 suppresses formation in C. dubliniensis derivatives while induced GFP controls
    retain it; CaPDE2 reduces filamentation without suppressing chlamydospores. Promoter
    swaps and inducible CdNRG1 support expression-context dependence. Figure9 adds
    the CAI4-derived MMC3 deletion phenotype without an inspected add-back. Bottcher2016
    Table2 and Figures5/7 add nutrient and light contrasts, retaining background differences
    and exceptions where combined nutrients still suppress the deletion strain. Figure8
    GFP is a promoter reporter, not native Nrg1 abundance. No direct target or Nrg1-to-RME1
    edge is claimed.'
  target_ids:
  - traitmech:000658
  evidence_ids:
  - source-19
  - source-2
  - source-9
  - source-10
- assessment_id: phenotype-interpretation
  area: graph
  topic: 'Edge4: development realizes the trait'
  outcome: supported
  summary: Main Figure2 combines characteristic enlarged cells, Csp1 fusion and PGA55-promoter
    signals with lipid/chitosan staining; the marker and morphology endpoints support
    the represented chlamydospore outcome. Formation does not establish survival,
    dormancy, infectivity or later germination. The broader formation-site-neutral
    fungal definition and natural-isolate example remain intact.
  target_ids:
  - traitmech:000658
  evidence_ids:
  - source-1
  - source-4
- assessment_id: native-reference-identity
  area: grounding
  topic: Four taxon-paired references and whole-protein identities
  outcome: supported
  summary: The native SC5314 records are Q59WD1 Rme1 (507 residues,119/1), Q5A287
    Sfl1 (805,132/2), Q5ACU9 Ndt80 (504,125/1) and Q5A0E5 Nrg1 (310,136/1), taxon237561/proteomeUP000000559.
    All507 Rme1 residues in Supplementary Figure3 match Q59WD1; the separately inspected
    native proteome supports the unreviewed entry. The 2005 Methods identifies SC5314
    CaNRG1 and ORF19.7150, preserving donor versus heterologous host. IPR052605 is
    a family; IPR013087 and IPR000232 are domains and are not whole-protein groundings.
    Native reference identity does not resequence experimental stocks or CEC2018 alleles.
  target_ids:
  - traitmech:000658
  evidence_ids:
  - source-1
  - source-17
  - source-19
  - source-15
  - source-14
  - source-11
  - source-12
  - source-13
- assessment_id: molecular-and-lineage-limits
  area: scope
  topic: Representative mechanism and retained gaps
  outcome: supported
  summary: The graph separates gene perturbation, RNA measurements, promoter-driven
    GFP, ChIP association and protein fusion localization. Positive feedback is contextual
    evidence rather than a complete molecular model. Supplementary Figure5 contains
    a caption/plot label discrepancy that is not propagated. SN76, BWP17, SC5314,
    CEC2018, CAI4 and heterologous host experiments remain distinguished. No universal
    environmental sensor, direct DNA binding, wall-building reaction, TOR/cAMP mechanism
    or additional fungal lineage is inferred.
  target_ids:
  - traitmech:000658
  evidence_ids:
  - source-1
  - source-17
  - source-18
  - source-2
  - source-19
findings: []
actions: []
links:
- research/chlamydospore-causal-curation-2026-12-10.md
- research/chlamydospore-causal-sources-2026-12-10.json
- history/records/fungal_chlamydospore_formation/2026-12-10T211936Z-codex-e5b677.yaml
limitations:
- Representative Candida genetic mechanism and author self-review, not independent
  sign-off or corpus completion.
- The full2020 main text, Methods, all six main figures, supplementary figures1-8
  and all84 addressed strain-table rows were inspected. Raw GEO data and other supplementary
  workbooks were not individually adjudicated.
- The full2016 main text, Methods, Tables1-2 and original Figures5/7 were inspected
  in this cycle. Other actual figures and supplements were not renewed; the retained
  Figure1 note belongs to earlier curation.
- All16 pages of the licensed2005 paper were read and Figures3-9/Table1 visually inspected.
  Figures1-2 were read through captions/text but not visually inspected. The licensed
  original remains outside Git.
- Downstream wall chemistry, direct regulatory targets, environmental sensing and
  mechanisms in other fungal lineages remain open. No engineered stock becomes a natural
  canonical example; PROPOSED mapping status is preserved.
- Nineteen originals have verified content hashes and durable registrations. Publication
  status comes from the actual captured receipts; pending does not mean shared.
tags:
- microbiology
- chlamydospore
- causal-graphs
- strain-context
```
