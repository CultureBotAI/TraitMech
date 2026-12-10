# Representative Tax1 phototaxis mechanism review

- Review: 20261210T122524Z-phototaxis-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T11:26:33Z
- Finished UTC: 2026-12-10T12:25:24Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The PCC-M Tax1 graph separates measured kinase-region phosphotransfer, native-locus requirements and PixH dosage effects on light-directed migration. It preserves the full-length kinase negative biochemical result and leaves receptor activation, native occupancy and motor handoff unresolved.

## Scope And Provenance

All nodes and edges of the new representative graph, three qualified native reference homologs and new discussion. Definition, mapping status, prior evidence, PCC-M canonical exemplar and optical discrepancies remain unchanged context.

Selection: Live inspection found no graph in this microbial behavioral trait. Primary biochemical, genetic, localization and tracking evidence was reviewed against the existing mechanism-gap discussion.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8c45b3522379d402e6a764b3df547aa6cb16ac7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000588 | data/traits/physiology/phototaxis.yaml | maintained | phototaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000588 | Maintained history validation passed. An append-only correction identifies Codex as the curator after the first scaffold retained its default actor name; the original history is preserved. |
| validate-products | passed | True | traitmech:000588 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| Source and graph canary | passed | True | traitmech:000588 | Fifteen graph/protein excerpts match the preserved primary text. Isolated graph, predicate, snippet and protein/taxon checks pass. Native Kazusa reference identity is retained without inventing a canonical phenotype example or exact PCC-M allele equality. |
| Full repository QC | passed | True | traitmech:000588 | Full QC passed on final committed source and regenerated products. |

## Scientific And Domain Assessments

### Catalytic region and native protein are distinct

graph: supported. Targets: traitmech:000588.

pixl enables phosphotransfer, with pixg and pixh supplying substrates. The direct positive assay uses His-PixLDeltaREC residues1–1253, not full-length native PixL. Supplement S3 shows no stable full-length autophosphorylation/substantial transfer under tested conditions. D326A/D52A and no-kinase controls, Coomassie protein presence and transient isolated-REC transfer are retained. No native in vivo transfer is claimed.

### Phosphorylation output versus protein abundance

graph: supported. Targets: traitmech:000588.

phosphotransfer promotes pixg_phosphorylation and pixh_phosphorylation. Autoradiographs establish labeled reaction outputs; PixH label decays faster in the replicate time course. These state nodes do not assert native cellular occupancy, persistent accumulation or simultaneous measurements with behavior. Total protein, phosphate transfer and signal lifetime remain distinct.

### Reduced PixG output without a uniquely established phosphate sink

evidence: supported. Targets: traitmech:000588.

pixh modulates pixg_phosphorylation based on tripartite kinase/regulator reactions and phosphoacceptor controls. The ATP-chase and enhanced PixH labeling do not uniquely resolve kinase turnover, direct regulator transfer or the complete native phosphate-sink route. Main Figure2D caption wording is interpreted against the original panel and Results.

### Functional genetic contributions to movement direction

graph: supported. Targets: traitmech:000588.

pixl, pixg and pixh contribute to oriented_migration. Full-length FLAG-PixL rescues its deletion, whereas REC deletion/D1326A do not. Native-locus wild-type PixG/PixH rescue positive migration; D326A or D52A variants remain negatively phototactic. Expression controls do not prove equal folding, and phosphorylation interpretation does not become direct native occupancy measurement. Loss of positive direction is not loss of all motility or phototaxis.

### Context-dependent dosage and directional phenotype

scope: supported. Targets: traitmech:000588.

pixh_abundance modulates oriented_migration based on induced PixH-eYFP versus D52A and repressed controls; directional_light modulates migration and migration confers the trait. PixH excess and native-locus phosphoacceptor loss are separate causes that can both reverse direction. Dark/red-light and white-light experiments are distinguished. Moving-colony sampling and track thresholds limit population scope; track counts are not biological-replicate counts. Colony expansion and speed alone do not anchor the trait.

### Interaction and localization do not directly measure motor activation

evidence: supported. Targets: traitmech:000588.

Han2022/2024 Y2H and localization results are retained as context for a bounded gap. PixG is unlikely to be phosphorylated in yeast; D326A may alter basal affinity. Both tagged PixG strains in WT backgrounds remain positive because native components remain. Recruitment versus association with already-polarized PilB1, ATPase activation, PixJ-to-PixL activation and initial polarity are not encoded as established causal edges. Figure6 is a model.

### Kazusa reference homologs versus motile PCC-M experimental alleles

grounding: supported. Targets: traitmech:000588.

Q55443/sll0043/PixL, Q55448/sll0038/PixG and Q55447/sll0039/PixH are native unreviewed Kazusa references, taxon1111708/proteomeUP000001425, lengths1402/402/119, entry171/139/139 and sequence1. Primary locus mapping and live native APIs jointly support their qualified homolog roles. Exact PCC-M allele equality is unverified; the references are not tagged/truncated/substituted constructs. No Kazusa phenotype example or taxonomy relabeling is used. Three protein nodes retain reviewed label-only whole-protein scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:europepmc:PMC11181946-fulltext-xml; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11181946/fullTextXML | supports | Original full-text XML; relevant Methods, Results and Discussion inspected; Original full-text XML |
| source-2 | doi:10.1093/femsml/uqae012; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/PMC11181946.1.pdf | supports | Original article; relevant main figures inspected; Original publication PDF |
| source-3 | source:pmc:han2024-supplement-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/uqae012_supplemental_file.pdf | supports | Original supplement; pages 3–11 visually inspected, including negative full-length kinase result, controls, tracking and strain tables; Original supplementary PDF |
| source-4 | source:pmc:han2024-figure1-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/uqae012fig1.jpg | supports | Original Figure 1 visually inspected with relevant Methods and Results; Original source figure JPEG |
| source-5 | source:pmc:han2024-figure2-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/uqae012fig2.jpg | supports | Original Figure 2 visually inspected with relevant Methods and Results; Original source figure JPEG |
| source-6 | source:pmc:han2024-figure3-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/uqae012fig3.jpg | supports | Original Figure 3 visually inspected with relevant Methods and Results; Original source figure JPEG |
| source-7 | source:pmc:han2024-figure4-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/uqae012fig4.jpg | supports | Original Figure 4 visually inspected with relevant Methods and Results; Original source figure JPEG |
| source-8 | source:pmc:han2024-figure5-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/uqae012fig5.jpg | supports | Original Figure 5 visually inspected with relevant Methods and Results; Original source figure JPEG |
| source-9 | source:pmc-cloud:PMC11181946-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/PMC11181946.1.json | context_only | Official article identity, license and source-object MD5 digests; Original public API JSON |
| source-10 | doi:10.1111/mmi.14872; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fmmi.14872 | supports | Original publication retrieved using configured Wiley TDM adapter; relevant pages 1–10 and Figures 1–4 visually inspected; Original publication PDF |
| source-11 | source:uniprot:Q55443-json; https://rest.uniprot.org/uniprotkb/Q55443.json | context_only | Native Kazusa reference identity; not asserted identical to experimental PCC-M alleles or engineered constructs; Original public API JSON |
| source-12 | source:uniprot:Q55447-json; https://rest.uniprot.org/uniprotkb/Q55447.json | context_only | Native Kazusa reference identity; not asserted identical to experimental PCC-M alleles or engineered constructs; Original public API JSON |
| source-13 | source:uniprot:Q55448-json; https://rest.uniprot.org/uniprotkb/Q55448.json | context_only | Native Kazusa reference identity; not asserted identical to experimental PCC-M alleles or engineered constructs; Original public API JSON |
| source-14 | source:uniprot:phototaxis-locus-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Candidate discovery by sll0043/sll0039/sll0038 loci; individual native entry responses independently checked; Original public API JSON |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide scientific completion is implied.
- Representative PCC-M Tax1 branch, not a complete receptor-to-pilus pathway or a universal cyanobacterial, bacterial or algal phototaxis mechanism.
- Full-length purified PixL negative results and positive truncated-region results are distinct from cellular complementation. Native occupancy and in vivo transfer were not directly measured.
- Direct receptor activation, exact PixH turnover route, phosphorylation-dependent motor binding, PilB recruitment/ATPase activation and initial polarity remain bounded gaps.
- Native Kazusa references are not verified identical to PCC-M alleles; the existing species-level, substrain-qualified canonical exemplar is preserved.
- Source numbering and a directional-statistic discrepancy are retained in inspection notes; no disputed numeric statistic or exact equal-speed assertion is propagated. Raw experimental data were not independently reanalyzed.
- Definition, mapping status, prior citations, optical-parameter discrepancies and the algal branch remain unchanged context.
- Actual library receipts and original rights are retained. Pending publication is not called shared; no paid research or author request was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T122524Z-phototaxis-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Representative Tax1 phototaxis mechanism review
started_at: '2026-12-10T11:26:33Z'
finished_at: '2026-12-10T12:25:24Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this source-based review; this is neither
    independent review nor human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The PCC-M Tax1 graph separates measured kinase-region phosphotransfer, native-locus
  requirements and PixH dosage effects on light-directed migration. It preserves the
  full-length kinase negative biochemical result and leaves receptor activation, native
  occupancy and motor handoff unresolved.
source:
  git_revision: 8c45b3522379d402e6a764b3df547aa6cb16ac7e
  state: git_commit
  inputs:
  - path: data/traits/physiology/phototaxis.yaml
    sha256: aac52736de53beeea1537745f11c05cc3ca78b67a7b250ea637c09c970b3e9d5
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
  - path: history/records/phototaxis/2026-12-10T120459Z-claude-code-3caabe.yaml
    sha256: 73523d1397f3067d53d8d551e022b1e47b5cd793d59b2b0a8e78a68156daf36e
    role: context
  - path: history/records/phototaxis/2026-12-10T120545Z-codex-3c9899.yaml
    sha256: e9fa974bd5c533b518e845e2dd31e21acf092500dc51c00890d79bac2806f91f
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/phototaxis-causal-curation-2026-12-10.md
    sha256: 1082f855482d232fb461d1144cff427c604b3bf3d579b8f79426d0cd8ad8b8da
    role: context
  - path: research/phototaxis-causal-sources-2026-12-10.json
    sha256: ade99d9e584f1e1258380a5ffd5fd274418df82c6c7b2c8495a97f6638203ce4
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All nodes and edges of the new representative graph, three qualified
    native reference homologs and new discussion. Definition, mapping status, prior
    evidence, PCC-M canonical exemplar and optical discrepancies remain unchanged
    context.
  selection: Live inspection found no graph in this microbial behavioral trait. Primary
    biochemical, genetic, localization and tracking evidence was reviewed against
    the existing mechanism-gap discussion.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000588
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this scientific observation.
targets:
- target_id: traitmech:000588
  path: data/traits/physiology/phototaxis.yaml
  label: phototaxis
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/phototaxis.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just validate-strict data/traits/physiology/phototaxis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just audit-uniprot --merge-existing --accession Q55443 --accession Q55448
    --accession Q55447
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained history validation passed. An append-only correction identifies
    Codex as the curator after the first scaffold retained its default actor name;
    the original history is preserved.
  target_ids:
  - traitmech:000588
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000588
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Source and graph canary
  status: passed
  required: true
  summary: Fifteen graph/protein excerpts match the preserved primary text. Isolated
    graph, predicate, snippet and protein/taxon checks pass. Native Kazusa reference
    identity is retained without inventing a canonical phenotype example or exact
    PCC-M allele equality.
  target_ids:
  - traitmech:000588
  command: uv run python .temp/causal-20261210/check_phototaxis_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on final committed source and regenerated products.
  target_ids:
  - traitmech:000588
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:europepmc:PMC11181946-fulltext-xml
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11181946/fullTextXML
  accessed_at: '2026-12-10T11:26:44.952458Z'
  support: supports
  summary: Original full-text XML; relevant Methods, Results and Discussion inspected;
    Original full-text XML
  snapshot_sha256: 3b917d8a15e9f09a5f3873f96fde5cc8bb86b7bd27195e40808534390577ac07
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1093/femsml/uqae012
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/PMC11181946.1.pdf
  accessed_at: '2026-12-10T11:30:29.051670Z'
  support: supports
  summary: Original article; relevant main figures inspected; Original publication
    PDF
  snapshot_sha256: 3cf79a78581ecd03663c91ae1bbeb548dd521cf3dd008e98217179c25e516dc4
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:han2024-supplement-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/uqae012_supplemental_file.pdf
  accessed_at: '2026-12-10T11:30:29.745588Z'
  support: supports
  summary: Original supplement; pages 3–11 visually inspected, including negative
    full-length kinase result, controls, tracking and strain tables; Original supplementary
    PDF
  snapshot_sha256: deeb4fc68f9819a9e4b88d9e84d0fa0b0f51121f61851e0f6df0e6afe914d437
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:han2024-figure1-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/uqae012fig1.jpg
  accessed_at: '2026-12-10T11:30:30.089247Z'
  support: supports
  summary: Original Figure 1 visually inspected with relevant Methods and Results;
    Original source figure JPEG
  snapshot_sha256: b101e924319282546ade85ea95eb53b25bd5bf360ac96b6bcb5c4196052c57fb
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:han2024-figure2-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/uqae012fig2.jpg
  accessed_at: '2026-12-10T11:30:30.542242Z'
  support: supports
  summary: Original Figure 2 visually inspected with relevant Methods and Results;
    Original source figure JPEG
  snapshot_sha256: 866ef69824bbc06da914fc653baa90fa236d9a4af9ee2059a88b4facc3068b86
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:han2024-figure3-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/uqae012fig3.jpg
  accessed_at: '2026-12-10T11:30:31.052432Z'
  support: supports
  summary: Original Figure 3 visually inspected with relevant Methods and Results;
    Original source figure JPEG
  snapshot_sha256: b3cf394fb3421377ca9371dd61d79424c3c003f8427c72dd2cae81e7348a1417
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:han2024-figure4-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/uqae012fig4.jpg
  accessed_at: '2026-12-10T11:30:31.562057Z'
  support: supports
  summary: Original Figure 4 visually inspected with relevant Methods and Results;
    Original source figure JPEG
  snapshot_sha256: 077f6001b1657ab69bce89c77377f5f253b44850d22c32be06b12b5fdeda8bee
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:han2024-figure5-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/uqae012fig5.jpg
  accessed_at: '2026-12-10T11:30:32.102050Z'
  support: supports
  summary: Original Figure 5 visually inspected with relevant Methods and Results;
    Original source figure JPEG
  snapshot_sha256: c41d37e18c04c399e0f4f7ca3b6e056fa136818e1da8c77c0ebed0fcf593d288
- evidence_id: source-9
  kind: database
  reference: source:pmc-cloud:PMC11181946-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11181946.1/PMC11181946.1.json
  accessed_at: '2026-12-10T11:29:57.305371Z'
  support: context_only
  summary: Official article identity, license and source-object MD5 digests; Original
    public API JSON
  snapshot_sha256: f5a177c72090341f1010c62f5e7bf5622fc42d5ae7af163fea57d071e609ce71
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1111/mmi.14872
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fmmi.14872
  accessed_at: '2026-12-10T11:27:42.899260Z'
  support: supports
  summary: Original publication retrieved using configured Wiley TDM adapter; relevant
    pages 1–10 and Figures 1–4 visually inspected; Original publication PDF
  snapshot_sha256: 783181460afe0d077d76d293e8b394b31e7e7ace4e1760597c192f77139867cc
- evidence_id: source-11
  kind: database
  reference: source:uniprot:Q55443-json
  locator: https://rest.uniprot.org/uniprotkb/Q55443.json
  accessed_at: '2026-12-10T11:37:30.494570Z'
  support: context_only
  summary: Native Kazusa reference identity; not asserted identical to experimental
    PCC-M alleles or engineered constructs; Original public API JSON
  snapshot_sha256: adcfe84fe84a0938317254de8e20d6c9b3ac36217639641072d3f7f853aa6138
- evidence_id: source-12
  kind: database
  reference: source:uniprot:Q55447-json
  locator: https://rest.uniprot.org/uniprotkb/Q55447.json
  accessed_at: '2026-12-10T11:37:30.394695Z'
  support: context_only
  summary: Native Kazusa reference identity; not asserted identical to experimental
    PCC-M alleles or engineered constructs; Original public API JSON
  snapshot_sha256: 39ba214b3d4e78a04c7981741a4a9476d39b0618e50129b79ba6c980dc7fd0b5
- evidence_id: source-13
  kind: database
  reference: source:uniprot:Q55448-json
  locator: https://rest.uniprot.org/uniprotkb/Q55448.json
  accessed_at: '2026-12-10T11:37:30.366705Z'
  support: context_only
  summary: Native Kazusa reference identity; not asserted identical to experimental
    PCC-M alleles or engineered constructs; Original public API JSON
  snapshot_sha256: bb781ad7f87c72ddd45b90f97c16f283437560120c2a4b3d1401463fc5e645b6
- evidence_id: source-14
  kind: database
  reference: source:uniprot:phototaxis-locus-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T11:28:08.443769Z'
  support: context_only
  summary: Candidate discovery by sll0043/sll0039/sll0038 loci; individual native
    entry responses independently checked; Original public API JSON
  snapshot_sha256: 41acdaba89f8d72379180cf6183e779e2998aeedb9721ed3bfe4e4fa6927ae6e
assessments:
- assessment_id: kinase-region-and-substrates
  area: graph
  topic: Catalytic region and native protein are distinct
  outcome: supported
  summary: pixl enables phosphotransfer, with pixg and pixh supplying substrates.
    The direct positive assay uses His-PixLDeltaREC residues1–1253, not full-length
    native PixL. Supplement S3 shows no stable full-length autophosphorylation/substantial
    transfer under tested conditions. D326A/D52A and no-kinase controls, Coomassie
    protein presence and transient isolated-REC transfer are retained. No native in
    vivo transfer is claimed.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - source-2
  - source-1
  - source-5
  - source-3
- assessment_id: reaction-and-state
  area: graph
  topic: Phosphorylation output versus protein abundance
  outcome: supported
  summary: phosphotransfer promotes pixg_phosphorylation and pixh_phosphorylation.
    Autoradiographs establish labeled reaction outputs; PixH label decays faster in
    the replicate time course. These state nodes do not assert native cellular occupancy,
    persistent accumulation or simultaneous measurements with behavior. Total protein,
    phosphate transfer and signal lifetime remain distinct.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - source-2
  - source-5
  - source-3
- assessment_id: pixh-biochemical-modulation
  area: evidence
  topic: Reduced PixG output without a uniquely established phosphate sink
  outcome: supported
  summary: pixh modulates pixg_phosphorylation based on tripartite kinase/regulator
    reactions and phosphoacceptor controls. The ATP-chase and enhanced PixH labeling
    do not uniquely resolve kinase turnover, direct regulator transfer or the complete
    native phosphate-sink route. Main Figure2D caption wording is interpreted against
    the original panel and Results.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - source-2
  - source-5
  - source-3
- assessment_id: native-locus-orientation
  area: graph
  topic: Functional genetic contributions to movement direction
  outcome: supported
  summary: pixl, pixg and pixh contribute to oriented_migration. Full-length FLAG-PixL
    rescues its deletion, whereas REC deletion/D1326A do not. Native-locus wild-type
    PixG/PixH rescue positive migration; D326A or D52A variants remain negatively
    phototactic. Expression controls do not prove equal folding, and phosphorylation
    interpretation does not become direct native occupancy measurement. Loss of positive
    direction is not loss of all motility or phototaxis.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - source-2
  - source-4
  - source-6
  - source-3
- assessment_id: dosage-light-trait
  area: scope
  topic: Context-dependent dosage and directional phenotype
  outcome: supported
  summary: pixh_abundance modulates oriented_migration based on induced PixH-eYFP
    versus D52A and repressed controls; directional_light modulates migration and
    migration confers the trait. PixH excess and native-locus phosphoacceptor loss
    are separate causes that can both reverse direction. Dark/red-light and white-light
    experiments are distinguished. Moving-colony sampling and track thresholds limit
    population scope; track counts are not biological-replicate counts. Colony expansion
    and speed alone do not anchor the trait.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - source-2
  - source-6
  - source-7
  - source-8
  - source-3
- assessment_id: unresolved-motor-handoff
  area: evidence
  topic: Interaction and localization do not directly measure motor activation
  outcome: supported
  summary: Han2022/2024 Y2H and localization results are retained as context for a
    bounded gap. PixG is unlikely to be phosphorylated in yeast; D326A may alter basal
    affinity. Both tagged PixG strains in WT backgrounds remain positive because native
    components remain. Recruitment versus association with already-polarized PilB1,
    ATPase activation, PixJ-to-PixL activation and initial polarity are not encoded
    as established causal edges. Figure6 is a model.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - source-10
  - source-2
  - source-6
  - source-7
  - source-3
- assessment_id: native-reference-scope
  area: grounding
  topic: Kazusa reference homologs versus motile PCC-M experimental alleles
  outcome: supported
  summary: Q55443/sll0043/PixL, Q55448/sll0038/PixG and Q55447/sll0039/PixH are native
    unreviewed Kazusa references, taxon1111708/proteomeUP000001425, lengths1402/402/119,
    entry171/139/139 and sequence1. Primary locus mapping and live native APIs jointly
    support their qualified homolog roles. Exact PCC-M allele equality is unverified;
    the references are not tagged/truncated/substituted constructs. No Kazusa phenotype
    example or taxonomy relabeling is used. Three protein nodes retain reviewed label-only
    whole-protein scope.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - source-11
  - source-13
  - source-12
  - source-14
  - source-10
  - source-4
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide scientific
  completion is implied.
- Representative PCC-M Tax1 branch, not a complete receptor-to-pilus pathway or a
  universal cyanobacterial, bacterial or algal phototaxis mechanism.
- Full-length purified PixL negative results and positive truncated-region results
  are distinct from cellular complementation. Native occupancy and in vivo transfer
  were not directly measured.
- Direct receptor activation, exact PixH turnover route, phosphorylation-dependent
  motor binding, PilB recruitment/ATPase activation and initial polarity remain bounded
  gaps.
- Native Kazusa references are not verified identical to PCC-M alleles; the existing
  species-level, substrain-qualified canonical exemplar is preserved.
- Source numbering and a directional-statistic discrepancy are retained in inspection
  notes; no disputed numeric statistic or exact equal-speed assertion is propagated.
  Raw experimental data were not independently reanalyzed.
- Definition, mapping status, prior citations, optical-parameter discrepancies and
  the algal branch remain unchanged context.
- Actual library receipts and original rights are retained. Pending publication is
  not called shared; no paid research or author request was made.
links:
- research/phototaxis-causal-curation-2026-12-10.md
- research/phototaxis-causal-sources-2026-12-10.json
- history/records/phototaxis/2026-12-10T120459Z-claude-code-3caabe.yaml
- history/records/phototaxis/2026-12-10T120545Z-codex-3c9899.yaml
tags:
- microbiology
- phototaxis
- causal-graphs
```
