# Pore patterning during formation of diatom valves

- Review: 20261220T011014Z-diatom-valve-cribrum-pore-patterning
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-19T23:46:11Z
- Finished UTC: 2026-12-20T01:10:14Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three dAnk proteins contribute to pore patterning in Thalassiosira pseudonana. The original data distinguish position, number and size. The evidence leaves the molecular template and the relation to silicate transport open.

## Scope And Provenance

Check all eight edges, the four taxon-qualified protein examples and the relationship of pore patterns and bridge formation to the frustule phenotype.

Selection: The earlier graph covered wall silica and bridges. The original pore comparisons identify a separate part of valve development.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5de1a297b726d8963e1e8a57d43f915f9ef92669.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000691 | data/traits/physiology/diatom_frustule_production.yaml | maintained | diatom frustule production |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000691 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000691 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000691 | All 21 excerpts matched original XML. Each dAnk protein maps to a single-accession row in Dataset S01. |
| candidate | passed | True | traitmech:000691 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000691 | The rendered graph matches all eight nodes and eight edges. Three protein examples and four predicate occurrences were added. All unrelated protein uses were preserved. |
| committed-inputs | passed | True | traitmech:000691 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000691 | Three passages matched Europe PMC abstracts. All 18 remaining excerpts matched the full text. |
| Live UniProt comparison | passed | True | traitmech:000691 | The four entries matched the expected taxa, entry versions and sequence versions. |

## Scientific And Domain Assessments

### Frustule production

identity: supported. Targets: traitmech:000691.

The trait concerns new siliceous wall elements. An inherited valve or a separate silica scale would not demonstrate this process.

### Which deposition steps are supported?

graph: supported. Targets: traitmech:000691.

Silicanin-1 contributes to deposition and to bridge formation. The micrographs in the pore study show that the small openings develop as the silica layer spreads between valve ribs. Both features belong to deposition. A direct interaction between the proteins remains unverified.

### How do the single-mutant outcomes differ?

graph: supported. Targets: traitmech:000691.

Loss of dAnk1 favors a central row. Loss of dAnk2 raises density and loss of dAnk3 leaves gaps in rows. Rescue outcomes support contributions to patterning. The neutral predicate accommodates the different directions.

### How were density and recovery assessed?

evidence: supported. Targets: traitmech:000691.

Figure 3 plots counts per area. This resolves the unit in the dAnk3 sentence. Each altered group has three lines. The plotted medians differ among lines, and the valve counts do not give independent cultures.

### What does the double-mutant comparison show?

evidence: supported. Targets: traitmech:000691.

Long gaps were more frequent with limited silicate. The single-mutant percentage that differs between the prose and Fig. 2B was left out. The separate measurement of insoluble silica accounts for cell size. Equivalence of total silica remains unproven.

### Do the references identify the individual proteins?

grounding: supported. Targets: traitmech:000691.

Each numbered locus has a unique row in the original supplement. The three unreviewed accessions and the earlier Sin1 entry belong to the same reference proteome. The generic graph nodes remain distinct from the accession examples and the broader protein families.

### Which observations are independent?

provenance: supported. Targets: traitmech:000691.

The XML and PDF versions of each paper describe the same study. The follow-up used previously reported single mutants. Archive identity and local registration were checked for all 19 objects. The manifest records the publication status of each object.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| gorlich2019xml | doi:10.1038/s42003-019-0436-0; https://doi.org/10.1038/s42003-019-0436-0 — Results, Table 1 and Figures 2 and 3a | supports | All three lines retained substantial silica. Valve bridge density was lower in each of the three lines than in the wild type. |
| gorlichassets | source:pmc:PMC6599040:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6599040/supplementaryFiles — Supplementary Data 1 B3:E22 and Data 5 C3:F8, rows 97–101. Supplementary Table 2. Reporting summary, page 2. | supports | The worksheet repeats the wild-type amount in three knockout columns. Group-specific amounts reproduce the densities in the supplementary table. The authors report that counting the bridges was not replicated. |
| kotzsch2017xml | doi:10.1186/s12915-017-0400-8; https://doi.org/10.1186/s12915-017-0400-8 — Accession statement and description of developing valves in sibling cells | supports | The article identifies the reference protein and provides direct evidence of new valve deposition in the represented diatom. |
| sin1query | source:uniprot:silicanin1-reference-query:json; https://rest.uniprot.org/uniprotkb/search — B8CBQ8 reference in the earlier assessment | supports | The retained Sin1 example has the same accession and taxon as before. |
| taxonomy35128 | source:uniprot:taxonomy:35128:json; https://rest.uniprot.org/taxonomy/35128 — Taxon entry 35128 | supports | Thalassiosira pseudonana is the species in the two valve comparisons. |
| proteome | source:uniprot:proteome:UP000001449:json; https://rest.uniprot.org/proteomes/UP000001449 — Reference proteome UP000001449 | supports | The species assignment agrees with all four protein examples. |
| bedoshvili2018abstract | doi:10.1007/s00709-017-1199-4; https://doi.org/10.1007/s00709-017-1199-4 — Abstract, frustule morphogenesis | supports | The definition concerns the formation of a wall. Possession of an older valve alone would not establish production. |
| aram2024xml | doi:10.1038/s41467-024-52211-x; https://doi.org/10.1038/s41467-024-52211-x — Description of cell wall elements | supports | Valves and girdle bands are distinct parts of the cell wall. Their presence need not indicate simultaneous synthesis. |
| porexml | doi:10.1073/pnas.2211549119; https://pmc-oa-opendata.s3.amazonaws.com/PMC9894196.1/PMC9894196.1.xml — Results on pore distribution and recovery in Figs. 2 and 3 | supports | The position and density changes differ between loss of dAnk1, dAnk2 and dAnk3. Rescue groups approached the wild-type pattern. |
| availxml | doi:10.1038/s42003-026-10583-4; https://pmc-oa-opendata.s3.amazonaws.com/PMC13652820.1/PMC13652820.1.xml — Results on silica supply and Methods on size correction | supports | The phenotype of the double mutant varies with silicate supply. The insoluble measurement includes normalization by squared cell diameter. |
| vpdata | source:pmc:PMC9894196-sd01-xlsx; https://pmc-oa-opendata.s3.amazonaws.com/PMC9894196.1/pnas.2211549119.sd01.xlsx — Dataset S01, Sheet1 rows 258, 365 and 969 | supports | The named loci are unambiguous among 1,090 groups containing 1,132 distinct accessions. They have 11, 10 and 7 peptide hits in row order. |
| ankone | source:uniprot:B8C482-json; https://rest.uniprot.org/uniprotkb/B8C482.json — B8C482, THAPSDRAFT_23225 | supports | Unreviewed reference for dAnk1 in proteome UP000001449. The protein name comes from the article. |
| anktwo | source:uniprot:B8C237-json; https://rest.uniprot.org/uniprotkb/B8C237.json — B8C237, THAPSDRAFT_5147 | supports | Unreviewed reference for dAnk2. Its ankyrin domain and repeat assignments are broader than the specific protein. |
| ankthree | source:uniprot:B8BSB4-json; https://rest.uniprot.org/uniprotkb/B8BSB4.json — B8BSB4, THAPSDRAFT_21058 | supports | Unreviewed reference for dAnk3. The comparison uses locus and accession together. |
| porepdf | doi:10.1073/pnas.2211549119; https://pmc-oa-opendata.s3.amazonaws.com/PMC9894196.1/PMC9894196.1.pdf — Pages 3–5 and 7, Figs. 1–4 | supports | The original plot divides counts by area and distinguishes individual lines. The developmental diagrams illustrate a proposed model. |
| availpdf | doi:10.1038/s42003-026-10583-4; https://pmc-oa-opendata.s3.amazonaws.com/PMC13652820.1/PMC13652820.1.pdf — Pages 2–4 and 7, Figs. 1–3 and 6 | supports | The plotted single-mutant patterns recur. The four categories in Figure 6 account for all 14 datasets with gaps among 23 datasets. |
| earlier | reviews/structured/20261219T164529Z-diatom-frustule-silica-and-valve-bridges/review.yaml; Previous graph and silica worksheet comparison | supports | The previous review distinguishes the amount of silica from bridge density and records the correction to the worksheet calculation. |
| go | Gene Ontology; Pinned GO release, active labels and synonyms for diatom and silica processes | supports | The response and cuticle terms do not identify patterning of openings in diatom valves. |

## Limits And Additional Notes

- Changes in density differ among paralogs. The placement of pores and total wall formation are distinct outcomes.
- One density unit in Heintze et al. lacks the negative sign in the text. Figure 3 gives the denominator.
- The 2026 article reuses the published single mutants. Its Figure 2B and text differ for the dAnk1 single-mutant gap percentage. That estimate is excluded.
- The insoluble silica comparison includes a cell-size correction. Nonsignificant comparisons do not establish equivalence.
- Vesicle partners, the role of a phase boundary and the molecular link to silicate availability remain open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T011014Z-diatom-valve-cribrum-pore-patterning
kind: record
repository: culturebotai/TraitMech
title: Pore patterning during formation of diatom valves
started_at: '2026-12-19T23:46:11Z'
finished_at: '2026-12-20T01:10:14Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original figures, workbook and reference
    entries. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Three dAnk proteins contribute to pore patterning in Thalassiosira pseudonana.
  The original data distinguish position, number and size. The evidence leaves the
  molecular template and the relation to silicate transport open.
source:
  git_revision: 5de1a297b726d8963e1e8a57d43f915f9ef92669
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
  - path: app/dashboard/priority.html
    sha256: cb1824db696e02f9973d50efc8d0a3ff05778b6a38d8362811d35db084742ddc
    role: context
  - path: app/dashboard/priority.json
    sha256: 5087af18534b0bb61a99c55b03d7329e38d3fa7a649a69e71af90ea1b66bbd2b
    role: context
  - path: app/discussions/data.js
    sha256: 0963eada296a8fcccfebe918989399b1dfdfab71af18f4cb7ce3b960a7333137
    role: context
  - path: data/traits/physiology/diatom_frustule_production.yaml
    sha256: e46224bc71295f86acd5ea2d8057e52e45e3aeffcd08a319cf10615399d736e8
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/diatom_frustule_production/2026-12-19T154453Z-codex-ce5f3d.yaml
    sha256: b39610b4d649da4f2199d67ee331565da6d3b6e15be059b5bf5313de550340c0
    role: context
  - path: history/records/diatom_frustule_production/2026-12-19T234745Z-codex-a7985a.yaml
    sha256: e2ebb69ce0d98e4d16110a37e9f635a1c93919d67b53de65bd1e3e43459fefc8
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 1a8571153e46112821c646aa6dc964837968d2fccd4800556cbb559d088a4ec2
    role: context
  - path: pages/category/physiology.html
    sha256: 5947f27b4b947e893daed98ef3095c7db6464b035eddb5ff1b3549649231d4f9
    role: context
  - path: pages/data/traits.json
    sha256: b13ce90f81813e7e3f8f0d903244920a7804fc0f8ad6d1de9c708b2c667f2735
    role: context
  - path: pages/traits/physiology/diatom_frustule_production.html
    sha256: 6be80da6c0689645035c65b122165a1e09dc638a334f9caf68a6777e52525671
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8b7092dfdbe9e2c506c7513f15ae8e39d8f8c23047c46066bb381d1ad309c1ab
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d1cf7420c343af15f8873b08f496009e3c6f906b6fd9931b4de0eac33b220979
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 328613f6f9dd3924f266c18ec777498283361df0a1969156b1197a161e72c887
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 02c3ba9ab3c58c17c9fd0e808cec296e58b059c8e1ea2d24335df1e82b83859f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 5eebe732f925b6c14191017bd2cac1474eabae30edb4a29a6f8bf2a47280b92a
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: fed17dd2d9a70ec39dc2cb008fb8994bfc4b90b09995c9f3393034436f29777f
    role: context
  - path: research/diatom_frustule_production-causal-research-2026-12-19-pores.md
    sha256: 20544d1f669a921297f939989e085f1c9c79dac65c4885799d6cc31138a61cfa
    role: context
  - path: research/diatom_frustule_production-causal-research-2026-12-19.md
    sha256: 61a86109cb474473f5b5b2e6235eebe8e7c80cc9769ae5f13e08ac3af88ab632
    role: context
  - path: research/diatom_frustule_production-causal-sources-2026-12-15.json
    sha256: 9b4de683e76cb2e3667da561ac8cc46f7b143c03fd1bee6260d07f2360d6546f
    role: context
  - path: research/diatom_frustule_production-causal-sources-2026-12-19-pores.json
    sha256: 6d32b8d556f682134880aea210022e8f255c7e03ea0659c616255c741c0d1122
    role: context
  - path: research/diatom_frustule_production-causal-sources-2026-12-19.json
    sha256: eac0f3636c22ac7554d1a47c3fd8cb03eafea08617436ff948715aa5b37f38b2
    role: context
  - path: reviews/structured/20261216T031244Z-diatom-frustule-sin1/review.yaml
    sha256: 5d62185de8c7fc0fb4a04ed74e8f1e12975ccda029988f0654b8b80e9ac9fd6a
    role: context
  - path: reviews/structured/20261219T164529Z-diatom-frustule-silica-and-valve-bridges/review.yaml
    sha256: 200b18872fc523606cd03ddb06e1a4fc8e8d9d700ae6d0f5f19594da24b355b4
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/diatom_frustule_production.yaml
  target_id: traitmech:000691
  label: diatom frustule production
  ownership_note: Compare pore placement, density and silicate dependence in diatom
    valves. Keep the previous Sin1 evidence and its limitations intact.
scope:
  description: Check all eight edges, the four taxon-qualified protein examples and
    the relationship of pore patterns and bridge formation to the frustule phenotype.
  selection: The earlier graph covered wall silica and bridges. The original pore
    comparisons identify a separate part of valve development.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000691
  exclusions:
  - target: Reconstruction of raw tomograms and inference of an intracellular template
    reason: The claims use the published micrographs, distributions and source table.
      They do not require a particular physical template.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000691
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000691
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All 21 excerpts matched original XML. Each dAnk protein maps to a single-accession
    row in Dataset S01.
  target_ids:
  - traitmech:000691
  command: uv run --offline python .temp/causal-20261210/verify_porepattern_sources_v247.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the graph, predicate, snippet, protein coverage and
    node type checks in the source corpus.
  target_ids:
  - traitmech:000691
  command: uv run --offline python .temp/causal-20261210/check_valveholes_candidates_v257.py
    valveholes check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The rendered graph matches all eight nodes and eight edges. Three protein
    examples and four predicate occurrences were added. All unrelated protein uses
    were preserved.
  target_ids:
  - traitmech:000691
  command: uv run --offline python .temp/causal-20261210/verify_valveholes_products_v257.py
    valveholes v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000691
  command: uv run --offline python .temp/causal-20261210/inspect_valveholes_final_v1.py
    valveholes v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Three passages matched Europe PMC abstracts. All 18 remaining excerpts
    matched the full text.
  target_ids:
  - traitmech:000691
  command: just verify-snippets --record .temp/causal-20261210/porepattern-record-draft.yaml
    --out .temp/causal-20261210/porepattern-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-entries
  name: Live UniProt comparison
  status: passed
  required: true
  summary: The four entries matched the expected taxa, entry versions and sequence
    versions.
  target_ids:
  - traitmech:000691
  command: just audit-uniprot --traits-dir .temp/causal-20261210/valveholes-joint-pilot247-candidates
    --out .temp/causal-20261210/porepattern-canary-uniprot.tsv --accession B8CBQ8,B8C482,B8C237,B8BSB4
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: gorlich2019xml
  kind: primary_source
  reference: doi:10.1038/s42003-019-0436-0
  locator: https://doi.org/10.1038/s42003-019-0436-0 — Results, Table 1 and Figures
    2 and 3a
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: All three lines retained substantial silica. Valve bridge density was lower
    in each of the three lines than in the wild type.
  snapshot_sha256: 4db334be9a7fba67544ac3eee445749af61a43cca99d2a8b6324e2029e845102
- evidence_id: gorlichassets
  kind: primary_source
  reference: source:pmc:PMC6599040:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6599040/supplementaryFiles
    — Supplementary Data 1 B3:E22 and Data 5 C3:F8, rows 97–101. Supplementary Table
    2. Reporting summary, page 2.
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: The worksheet repeats the wild-type amount in three knockout columns. Group-specific
    amounts reproduce the densities in the supplementary table. The authors report
    that counting the bridges was not replicated.
  snapshot_sha256: d0021e79e7fde0727d2021beef674c919cc0b01e65b761b2f965da425495de60
- evidence_id: kotzsch2017xml
  kind: primary_source
  reference: doi:10.1186/s12915-017-0400-8
  locator: https://doi.org/10.1186/s12915-017-0400-8 — Accession statement and description
    of developing valves in sibling cells
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: The article identifies the reference protein and provides direct evidence
    of new valve deposition in the represented diatom.
  snapshot_sha256: 36d0860e50b9c8f0d9225ed617629c00071f481f28bda1afec3b675e8b4c6c06
- evidence_id: sin1query
  kind: database
  reference: source:uniprot:silicanin1-reference-query:json
  locator: https://rest.uniprot.org/uniprotkb/search — B8CBQ8 reference in the earlier
    assessment
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: The retained Sin1 example has the same accession and taxon as before.
  snapshot_sha256: 8bd7a1b1f50d190e21ea28401f1f40ec7cc800b7a2b004f3cc55080440f3fe65
- evidence_id: taxonomy35128
  kind: database
  reference: source:uniprot:taxonomy:35128:json
  locator: https://rest.uniprot.org/taxonomy/35128 — Taxon entry 35128
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: Thalassiosira pseudonana is the species in the two valve comparisons.
  snapshot_sha256: f02a43ed8b2af5a354a13319400a4b21213b89b119ed8d93d5caffa1b7ebb56e
- evidence_id: proteome
  kind: database
  reference: source:uniprot:proteome:UP000001449:json
  locator: https://rest.uniprot.org/proteomes/UP000001449 — Reference proteome UP000001449
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: The species assignment agrees with all four protein examples.
  snapshot_sha256: 47f33d57da7ad76178ac7e229bee662771b20ca09d1d3fb39bd451063d4adc95
- evidence_id: bedoshvili2018abstract
  kind: primary_source
  reference: doi:10.1007/s00709-017-1199-4
  locator: https://doi.org/10.1007/s00709-017-1199-4 — Abstract, frustule morphogenesis
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: The definition concerns the formation of a wall. Possession of an older
    valve alone would not establish production.
  snapshot_sha256: d4e16cd71ecf5a8b0c2c2902d827ede8866a588a89e2b2b6ea39e361c0567bfe
- evidence_id: aram2024xml
  kind: primary_source
  reference: doi:10.1038/s41467-024-52211-x
  locator: https://doi.org/10.1038/s41467-024-52211-x — Description of cell wall elements
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: Valves and girdle bands are distinct parts of the cell wall. Their presence
    need not indicate simultaneous synthesis.
  snapshot_sha256: 7621599f1b24d49735667b034c7009199ba6f818871cee7d87de87544d4ac39d
- evidence_id: porexml
  kind: primary_source
  reference: doi:10.1073/pnas.2211549119
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9894196.1/PMC9894196.1.xml
    — Results on pore distribution and recovery in Figs. 2 and 3
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: The position and density changes differ between loss of dAnk1, dAnk2 and
    dAnk3. Rescue groups approached the wild-type pattern.
  snapshot_sha256: 8821a565fa44c03a5d54fcc36437ebf2b6f9a2c8612fcfc60e4b6a13e8f81e4e
- evidence_id: availxml
  kind: primary_source
  reference: doi:10.1038/s42003-026-10583-4
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13652820.1/PMC13652820.1.xml
    — Results on silica supply and Methods on size correction
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: The phenotype of the double mutant varies with silicate supply. The insoluble
    measurement includes normalization by squared cell diameter.
  snapshot_sha256: 4b6e9064ff96d3e4d7d5f44ffe3fc843182b0116f1eb9ddd3653aa802dbfcb55
- evidence_id: vpdata
  kind: primary_source
  reference: source:pmc:PMC9894196-sd01-xlsx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9894196.1/pnas.2211549119.sd01.xlsx
    — Dataset S01, Sheet1 rows 258, 365 and 969
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: The named loci are unambiguous among 1,090 groups containing 1,132 distinct
    accessions. They have 11, 10 and 7 peptide hits in row order.
  snapshot_sha256: 8a1725f4b79e8e8ab81c01881ccbdeeb801fd81a99d8e0f243ed8c1d163b5c7d
- evidence_id: ankone
  kind: database
  reference: source:uniprot:B8C482-json
  locator: https://rest.uniprot.org/uniprotkb/B8C482.json — B8C482, THAPSDRAFT_23225
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: Unreviewed reference for dAnk1 in proteome UP000001449. The protein name
    comes from the article.
  snapshot_sha256: 3a1ec2f5204b4b4cba9d92c0fb1bdf848e67cc15a80bc0550503f57e9d0228c8
- evidence_id: anktwo
  kind: database
  reference: source:uniprot:B8C237-json
  locator: https://rest.uniprot.org/uniprotkb/B8C237.json — B8C237, THAPSDRAFT_5147
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: Unreviewed reference for dAnk2. Its ankyrin domain and repeat assignments
    are broader than the specific protein.
  snapshot_sha256: 69ba49dc5e4c5806219b85c5c5f6da3dc86e583149b729973accc6a9ebaadfe2
- evidence_id: ankthree
  kind: database
  reference: source:uniprot:B8BSB4-json
  locator: https://rest.uniprot.org/uniprotkb/B8BSB4.json — B8BSB4, THAPSDRAFT_21058
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: Unreviewed reference for dAnk3. The comparison uses locus and accession
    together.
  snapshot_sha256: 28bf3e10699f7baeac34540dc957b7d179fab7c0e55263c307136b1157edc650
- evidence_id: porepdf
  kind: primary_source
  reference: doi:10.1073/pnas.2211549119
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9894196.1/PMC9894196.1.pdf
    — Pages 3–5 and 7, Figs. 1–4
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: The original plot divides counts by area and distinguishes individual lines.
    The developmental diagrams illustrate a proposed model.
  snapshot_sha256: a9f3d1ab7e50d2aa5b356c53fc7c8b807bed697b6805168f33839e35d48224dd
- evidence_id: availpdf
  kind: primary_source
  reference: doi:10.1038/s42003-026-10583-4
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13652820.1/PMC13652820.1.pdf
    — Pages 2–4 and 7, Figs. 1–3 and 6
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: The plotted single-mutant patterns recur. The four categories in Figure
    6 account for all 14 datasets with gaps among 23 datasets.
  snapshot_sha256: 2e450713d3a008e0728b9b800670ef2b8086b04ff2810fce5fd6b730d3613c30
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261219T164529Z-diatom-frustule-silica-and-valve-bridges/review.yaml
  locator: Previous graph and silica worksheet comparison
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: The previous review distinguishes the amount of silica from bridge density
    and records the correction to the worksheet calculation.
  snapshot_sha256: 200b18872fc523606cd03ddb06e1a4fc8e8d9d700ae6d0f5f19594da24b355b4
- evidence_id: go
  kind: authority
  reference: Gene Ontology
  locator: Pinned GO release, active labels and synonyms for diatom and silica processes
  accessed_at: '2026-12-19T23:46:11Z'
  support: supports
  summary: The response and cuticle terms do not identify patterning of openings in
    diatom valves.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Frustule production
  outcome: supported
  summary: The trait concerns new siliceous wall elements. An inherited valve or a
    separate silica scale would not demonstrate this process.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - bedoshvili2018abstract
  - aram2024xml
  - kotzsch2017xml
- assessment_id: deposition
  area: graph
  topic: Which deposition steps are supported?
  outcome: supported
  summary: Silicanin-1 contributes to deposition and to bridge formation. The micrographs
    in the pore study show that the small openings develop as the silica layer spreads
    between valve ribs. Both features belong to deposition. A direct interaction between
    the proteins remains unverified.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - earlier
  - gorlich2019xml
  - gorlichassets
  - kotzsch2017xml
  - porepdf
- assessment_id: roles
  area: graph
  topic: How do the single-mutant outcomes differ?
  outcome: supported
  summary: Loss of dAnk1 favors a central row. Loss of dAnk2 raises density and loss
    of dAnk3 leaves gaps in rows. Rescue outcomes support contributions to patterning.
    The neutral predicate accommodates the different directions.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - porexml
  - porepdf
  - availxml
  - availpdf
- assessment_id: density
  area: evidence
  topic: How were density and recovery assessed?
  outcome: supported
  summary: Figure 3 plots counts per area. This resolves the unit in the dAnk3 sentence.
    Each altered group has three lines. The plotted medians differ among lines, and
    the valve counts do not give independent cultures.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - porexml
  - porepdf
- assessment_id: supply
  area: evidence
  topic: What does the double-mutant comparison show?
  outcome: supported
  summary: Long gaps were more frequent with limited silicate. The single-mutant percentage
    that differs between the prose and Fig. 2B was left out. The separate measurement
    of insoluble silica accounts for cell size. Equivalence of total silica remains
    unproven.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - availxml
  - availpdf
- assessment_id: names
  area: grounding
  topic: Do the references identify the individual proteins?
  outcome: supported
  summary: Each numbered locus has a unique row in the original supplement. The three
    unreviewed accessions and the earlier Sin1 entry belong to the same reference
    proteome. The generic graph nodes remain distinct from the accession examples
    and the broader protein families.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - porexml
  - vpdata
  - ankone
  - anktwo
  - ankthree
  - sin1query
  - proteome
  - taxonomy35128
  - go
- assessment_id: sources
  area: provenance
  topic: Which observations are independent?
  outcome: supported
  summary: The XML and PDF versions of each paper describe the same study. The follow-up
    used previously reported single mutants. Archive identity and local registration
    were checked for all 19 objects. The manifest records the publication status of
    each object.
  target_ids:
  - traitmech:000691
  evidence_ids:
  - porexml
  - porepdf
  - vpdata
  - availxml
  - availpdf
  - earlier
findings: []
actions: []
links:
- research/diatom_frustule_production-causal-sources-2026-12-19-pores.json
- research/diatom_frustule_production-causal-research-2026-12-19-pores.md
- history/records/diatom_frustule_production/2026-12-19T234745Z-codex-a7985a.yaml
- research/diatom_frustule_production-causal-sources-2026-12-19.json
- reviews/structured/20261219T164529Z-diatom-frustule-silica-and-valve-bridges/review.yaml
- research/diatom_frustule_production-causal-sources-2026-12-15.json
- reviews/structured/20261216T031244Z-diatom-frustule-sin1/review.yaml
limitations:
- Changes in density differ among paralogs. The placement of pores and total wall
  formation are distinct outcomes.
- One density unit in Heintze et al. lacks the negative sign in the text. Figure 3
  gives the denominator.
- The 2026 article reuses the published single mutants. Its Figure 2B and text differ
  for the dAnk1 single-mutant gap percentage. That estimate is excluded.
- The insoluble silica comparison includes a cell-size correction. Nonsignificant
  comparisons do not establish equivalence.
- Vesicle partners, the role of a phase boundary and the molecular link to silicate
  availability remain open.
tags:
- microbiology
- diatoms
- biomineralization
```
