# Lipid globules and crystals in Phycomyces gravitropism

- Review: 20261220T033003Z-gravitropism-phycomyces-lipid-globules
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-20T02:41:03Z
- Finished UTC: 2026-12-20T03:30:03Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The lipid globules float upward in tilted stage 1 stalks. The comparison of their abundance confounds temperature with globule count. The separate stage 4 comparison supports a contribution from crystal settling to bending.

## Scope And Provenance

Review gravitropism, the stage-specific observations, all seven relationships and the OCTIN sequence example.

Selection: The earlier graph documented crystal settling. A primary account also described flotation in young stalks.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 70939d2dc2c1a1c9feca51ec0d394142b7afc69f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000599 | data/traits/physiology/gravitropism.yaml | maintained | gravitropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000599 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000599 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000599 | The 15 excerpts match the original JATS paragraphs and indexed abstracts. All four pages of the 2013 PDF were checked against the article text. |
| candidate | passed | True | traitmech:000599 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000599 | All eight nodes and seven relationships match the rendered graph. Two additional predicate uses explain the exactness changes. The protein reports are unchanged. |
| committed-inputs | passed | True | traitmech:000599 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000599 | Eleven excerpts matched Europe PMC abstracts. The other four matched the 2013 and 2018 full-text XML articles. |
| Live UniProt comparison | passed | True | traitmech:000599 | The OCTIN precursor matches the reference taxon, entry version and sequence version. |

## Scientific And Domain Assessments

### What does the trait cover?

identity: supported. Targets: traitmech:000599.

Gravity can direct growth upward or downward. The fungal example shows upward bending. The wild-type polar angle comparison remains specific to its assay and strain.

### How strongly does settling explain curvature?

graph: supported. Targets: traitmech:000599.

Tilt precedes crystal settling. Three strains lacking crystals still bend upward in stage 4, with a slower and smaller response. This supports a contribution while leaving the residual response unexplained. The two papers may report overlapping observations.

### What is established about the young stalk?

graph: supported. Targets: traitmech:000599.

In stage 1 the globules belong to a buoyant subapical aggregate and redistribute upward after tilt. The first abstract reports about 50 µm below the apex and the later one specifies a center about 110 µm below it. The graph uses their shared subapical location. A temperature difference accompanies the comparison of curvature at different globule counts. The graph leaves out a causal link from this movement to bending.

### What do the arrowheads and time stamps show?

evidence: supported. Targets: traitmech:000599.

Figure 2 begins with the bottom frame and labels a vesicle cluster later in the series. Development could coincide with vacuolation. Figure 3 concerns touch. Neither the images nor the independent flux data establish a link from flotation to unequal growth.

### What does the OCTIN sequence represent?

grounding: supported. Targets: traitmech:000599.

The peptide evidence identifies a precursor of crystal proteins. Its reference taxon and intact sequence remain consistent with the previous assignment. The abbreviated strain designation in the paper leaves the exact experimental stock open.

### What terms match the new observations?

grounding: supported. Targets: traitmech:000599.

The terms examined specify a single droplet, motor transport, organismal buoyancy or molecular detection. The new nodes describe a group of globules and its observed redistribution, so each keeps a descriptive label.

### What was available?

provenance: supported. Targets: traitmech:000599.

The 1999 and 2004 claims about globules rely on indexed abstracts. The two versions of the 2013 study and those of the OCTIN paper each count once per study. The earlier strain history relies on a preserved text extraction.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| angle2004med | doi:10.1078/0176-1617-01082; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, polar angle and aiming error | supports | The measured threshold concerns a specific polar angle comparison in Phycomyces. It leaves the timing and direction of the new movement to the stage 1 report. |
| flux2012med | doi:10.1007/s00425-012-1738-3; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, ion fluxes near the tip | supports | The flux measurements address ionic responses in stage 1. They leave the link between displaced globules and growth unresolved. |
| octin2018pdf | doi:10.1371/journal.pbio.2004920; https://pmc-oa-opendata.s3.amazonaws.com/PMC5915273.1/PMC5915273.1.pdf — Figure 1 and Methods, identification of matrix proteins | supports | The mature ends and peptide assignments link the crystals to an OCTIN precursor. The printed strain designation differs from the reference strain name. |
| octin2018xml | doi:10.1371/journal.pbio.2004920; https://pmc-oa-opendata.s3.amazonaws.com/PMC5915273.1/PMC5915273.1.xml — JATS article, paragraph containing the peptide identification | supports | The text links p14, p46 and p55 to the same protein. The PDF and XML represent a single study. |
| octinentry | source:uniprot:A0A167P1Q1-json; https://rest.uniprot.org/uniprotkb/A0A167P1Q1.json — A0A167P1Q1, entry 30 and sequence 1 | supports | This unreviewed precursor is the existing sequence example for the crystal matrix. The assignment does not extend to the lipid globules. |
| protein1999med | doi:10.1016/s0273-1177(99)00400-7; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, displacement and bending | supports | The comparison links crystal settling with impaired bending in strains lacking crystals. The two reports from 1999 may overlap. |
| rhizoid1999med | doi:10.1007/s004250050744; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, rhizoid and protonemal directions | supports | Opposite growth directions in Chara illustrate the breadth of the trait definition. The mechanism in the graph is fungal. |
| schimek1999med | doi:10.1007/s004250050662; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, upward movement of globules and curvature of crystal-deficient strains | supports | Stage 1 globules collected on the upper side after a tilt. The comparison of crystal-deficient strains concerns stage 4. |
| stage2012xml | doi:10.4161/cib.22291; https://pmc-oa-opendata.s3.amazonaws.com/PMC3642927.1/PMC3642927.1.xml — JATS article, section on intracellular reorganization | supports | The author describes changing globule position and discusses coincident changes during development. |
| taxonomy | source:uniprot:taxonomy-763407-json; https://rest.uniprot.org/taxonomy/763407.json — Taxon 763407 | supports | The reference strain matches the existing example. The young stalks in the images lack an explicit strain assignment. |
| shakya2014web | DOI:10.1128/EC.00203-13; https://journals.asm.org/doi/pdf/10.1128/ec.00203-13 — Preserved publisher text, strain provenance | supports | The strain history distinguishes the natural isolate from a backcrossed line. The existing canonical example retains that qualification. |
| floatpub | DOI:10.1007/s00425-003-1145-x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=14605883&amp;retmode=xml — Abstract, topography, physical estimates and curvature | supports | The apical group of lipid globules is buoyant. Globule counts and curvature differed between groups that experienced different temperatures. |
| youngpdf | DOI:10.4161/cib.22291; https://pmc-oa-opendata.s3.amazonaws.com/PMC3642927.1/PMC3642927.1.pdf — Figures 1 to 3, pages 2 to 4 | supports | The sequence in Figure 2 starts at the bottom. The later arrows identify a cluster of vesicles. Figure 3 records the response to touch. |
| earlier | reviews/structured/20261216T171937Z-gravitropism-phycomyces-crystals/review.yaml; Prior full record review | supports | The earlier review assessed the influence of crystal displacement on upward growth and explained the limits of the sequence and strain assignments. |
| go | Gene Ontology; GO:0005811, GO:0031887, GO:0031413, GO:0009590, GO:0009959 and GO:0071258 | supports | The aggregate, flotation of intracellular globules and gravity response have distinct scopes. The specific negative gravitropism term refers to plant parts. |

## Limits And Additional Notes

- The reported subapical distances use different descriptions of the measured location. Only the 2004 abstract specifies the center.
- The temperature comparison leaves the separate effect of globule number on bending unresolved.
- Vacuolation may accompany normal development. The images do not track individual globules.
- The 1999 reports may describe overlapping experiments. The comparison of crystal-deficient strains concerns stage 4.
- The OCTIN sequence cannot resolve the difference between the printed strain designation and NRRL 1555. The stage 1 images lack a strain assignment.
- Indexed abstracts supply the 1999 flotation observation and the 2004 globule comparison. The publisher returned HTML previews for both requests.
- The link from movement of an inclusion to growth on opposite sides of the stalk remains open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T033003Z-gravitropism-phycomyces-lipid-globules
kind: record
repository: culturebotai/TraitMech
title: Lipid globules and crystals in Phycomyces gravitropism
started_at: '2026-12-20T02:41:03Z'
finished_at: '2026-12-20T03:30:03Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the archived passages, compared the original
    time series with the captions and assessed the limits of the two developmental
    comparisons.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The lipid globules float upward in tilted stage 1 stalks. The comparison
  of their abundance confounds temperature with globule count. The separate stage
  4 comparison supports a contribution from crystal settling to bending.
source:
  git_revision: 70939d2dc2c1a1c9feca51ec0d394142b7afc69f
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
    sha256: 5ef92e838b7e16879be47da6927d0a8a76fc1bdf7c526ab0a3231bc92630a0a3
    role: context
  - path: app/dashboard/priority.json
    sha256: dcff3adb5a01fb1ae0348e7d2a6180fdc72ad382e068015882dcab8e7dde41be
    role: context
  - path: app/discussions/data.js
    sha256: 0963eada296a8fcccfebe918989399b1dfdfab71af18f4cb7ce3b960a7333137
    role: context
  - path: data/traits/physiology/gravitropism.yaml
    sha256: b6b85031e6d14aa762744b31fd70d45ae0b7c551154bf9f94dcbb7cfbb3c1960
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
  - path: history/records/gravitropism/2026-10-04T153928Z-codex-c87cd2.yaml
    sha256: 00356d12115a0bf145a8575fde10871db05f3821388d7784afde9ed271d30544
    role: context
  - path: history/records/gravitropism/2026-10-04T160925Z-codex-57a28c.yaml
    sha256: f88dbf4e2dd4d669254f1c07c94d7519ff3e782105fadb015108d3b5b78e383d
    role: context
  - path: history/records/gravitropism/2026-12-16T162352Z-codex-09d430.yaml
    sha256: 146f6d91a65b9dacb5a3eb8d8258e1f5216de94a4a81da07a51e97d8b2cb37a3
    role: context
  - path: history/records/gravitropism/2026-12-20T024147Z-codex-326479.yaml
    sha256: 4eac69c9999789b156c7b9b14bc0cb3bf8d71aa2a20ca60d78eb758f3dbc44c5
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: f1c1d484971c547a11f29a609a7ad6156f0251a0e040403cedde1f6721df063c
    role: context
  - path: pages/category/physiology.html
    sha256: 48488df0fca1856b141578ea248dc10b43abd1ce4c580110692323c442c0a43b
    role: context
  - path: pages/data/traits.json
    sha256: d8a19b356c5109ec64e50ae417d7aa643ed71e876b8042e8f8c458ff6f260c85
    role: context
  - path: pages/traits/physiology/gravitropism.html
    sha256: 691f1b56a1b42cd54aef2589217f05c546925bb3f1fa8264fffdf2e52b26858d
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 2b20c66f8056ff60731913a2181bf2bf5b2facd2d810bb05939b03aea0765b6f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 82282fbc4663fe61e983d0529c7b7e0ee117c93ca4ba732cef821fa7412d80fc
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 328613f6f9dd3924f266c18ec777498283361df0a1969156b1197a161e72c887
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b5d838dfcfeaa6370177c5cc1a712f6b0b6dace6f0b26f6c9740c293cee7d908
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 2e6726a5e122644c87f977ba4bc8ae1006818d8a274b083cc770016223dca86e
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
  - path: research/gravitropism-causal-research-2026-12-16.md
    sha256: dee335d76748498bb21b923681651937d709139cef9be5b940ba15b6ece9fd8c
    role: context
  - path: research/gravitropism-causal-research-2026-12-20.md
    sha256: c0cedfc942745119b698062e8d5614a2b78a33bc96cb58444682b462f8cbce14
    role: context
  - path: research/gravitropism-causal-sources-2026-12-16.json
    sha256: 1e37391c5db10a15b0c0de0765c6bb3abdce3d142bf0422c041f2f2da706ccee
    role: context
  - path: research/gravitropism-causal-sources-2026-12-20.json
    sha256: a9065d684b9ae66859711e2b9eca66c4d1c1d0efd29f1d527e40575a73873911
    role: context
  - path: reviews/structured/20261216T171937Z-gravitropism-phycomyces-crystals/review.yaml
    sha256: 267b32c97c7892e0c8d6bbd3c040a212a6585ccb43957547b48cc2ae05212f69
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
  path: data/traits/physiology/gravitropism.yaml
  target_id: traitmech:000599
  label: gravitropism
  ownership_note: Check upper-side redistribution of globules in stage 1 independently
    of crystal settling, development and stage 4 bending.
scope:
  description: Review gravitropism, the stage-specific observations, all seven relationships
    and the OCTIN sequence example.
  selection: The earlier graph documented crystal settling. A primary account also
    described flotation in young stalks.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000599
  exclusions:
  - target: Molecular coupling of globule movement to differential growth
    reason: The available comparisons leave a direct link unresolved.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000599
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000599
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: The 15 excerpts match the original JATS paragraphs and indexed abstracts.
    All four pages of the 2013 PDF were checked against the article text.
  target_ids:
  - traitmech:000599
  command: uv run --offline python .temp/causal-20261210/verify_globuleshift_sources_v249.py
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
  - traitmech:000599
  command: uv run --offline python .temp/causal-20261210/check_risingglobules_candidates_v257.py
    risingglobules check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: All eight nodes and seven relationships match the rendered graph. Two additional
    predicate uses explain the exactness changes. The protein reports are unchanged.
  target_ids:
  - traitmech:000599
  command: uv run --offline python .temp/causal-20261210/verify_risingglobules_products_v257.py
    risingglobules v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000599
  command: uv run --offline python .temp/causal-20261210/inspect_risingglobules_final_v1.py
    risingglobules v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Eleven excerpts matched Europe PMC abstracts. The other four matched the
    2013 and 2018 full-text XML articles.
  target_ids:
  - traitmech:000599
  command: just verify-snippets --record .temp/causal-20261210/globuleshift-record-draft.yaml
    --out .temp/causal-20261210/globuleshift-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-entries
  name: Live UniProt comparison
  status: passed
  required: true
  summary: The OCTIN precursor matches the reference taxon, entry version and sequence
    version.
  target_ids:
  - traitmech:000599
  command: just audit-uniprot --traits-dir .temp/causal-20261210/risingglobules-joint-pilot249-candidates
    --out .temp/causal-20261210/globuleshift-canary-uniprot.tsv --accession A0A167P1Q1
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: angle2004med
  kind: primary_source
  reference: doi:10.1078/0176-1617-01082
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, polar
    angle and aiming error
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: The measured threshold concerns a specific polar angle comparison in Phycomyces.
    It leaves the timing and direction of the new movement to the stage 1 report.
  snapshot_sha256: 5b0f3d8c972466d3ff5ad61c6e9fb5fea58ec4c427a7bd3a3d7ec46574b77031
- evidence_id: flux2012med
  kind: primary_source
  reference: doi:10.1007/s00425-012-1738-3
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, ion
    fluxes near the tip
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: The flux measurements address ionic responses in stage 1. They leave the
    link between displaced globules and growth unresolved.
  snapshot_sha256: e5c26143e8065e0b0922d2c33f2d43e4a72dd46fea75e7799aecc779d6fa70b3
- evidence_id: octin2018pdf
  kind: primary_source
  reference: doi:10.1371/journal.pbio.2004920
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5915273.1/PMC5915273.1.pdf
    — Figure 1 and Methods, identification of matrix proteins
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: The mature ends and peptide assignments link the crystals to an OCTIN precursor.
    The printed strain designation differs from the reference strain name.
  snapshot_sha256: 909e115227ecf9509eef919d7c87636a7d1b33d74f271359fffc16ff327a0a0b
- evidence_id: octin2018xml
  kind: primary_source
  reference: doi:10.1371/journal.pbio.2004920
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5915273.1/PMC5915273.1.xml
    — JATS article, paragraph containing the peptide identification
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: The text links p14, p46 and p55 to the same protein. The PDF and XML represent
    a single study.
  snapshot_sha256: b4f79835111b9aee3861187990b33203d7c56765e41cc2dacf6a75ec4b3ac77b
- evidence_id: octinentry
  kind: database
  reference: source:uniprot:A0A167P1Q1-json
  locator: https://rest.uniprot.org/uniprotkb/A0A167P1Q1.json — A0A167P1Q1, entry
    30 and sequence 1
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: This unreviewed precursor is the existing sequence example for the crystal
    matrix. The assignment does not extend to the lipid globules.
  snapshot_sha256: 0b70ad0e33326a62f6cf0de02974d7b6106e48147daf1e4ec75e4bfc7c95f005
- evidence_id: protein1999med
  kind: primary_source
  reference: doi:10.1016/s0273-1177(99)00400-7
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, displacement
    and bending
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: The comparison links crystal settling with impaired bending in strains
    lacking crystals. The two reports from 1999 may overlap.
  snapshot_sha256: fa06b7ee9f7a62fa9c7e52d26cc0791fcadc09b616cd530aaa16ca19c51448fa
- evidence_id: rhizoid1999med
  kind: primary_source
  reference: doi:10.1007/s004250050744
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, rhizoid
    and protonemal directions
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: Opposite growth directions in Chara illustrate the breadth of the trait
    definition. The mechanism in the graph is fungal.
  snapshot_sha256: 155a842718eb483d7bc0fed1677419f3cfd0048ee0d7cba48de6dfd1131bc83d
- evidence_id: schimek1999med
  kind: primary_source
  reference: doi:10.1007/s004250050662
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, upward
    movement of globules and curvature of crystal-deficient strains
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: Stage 1 globules collected on the upper side after a tilt. The comparison
    of crystal-deficient strains concerns stage 4.
  snapshot_sha256: 3e64028a6425e8815a1f648a87a5c4bbf5777afbb7d306f36082fe1ff81f7015
- evidence_id: stage2012xml
  kind: primary_source
  reference: doi:10.4161/cib.22291
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3642927.1/PMC3642927.1.xml
    — JATS article, section on intracellular reorganization
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: The author describes changing globule position and discusses coincident
    changes during development.
  snapshot_sha256: 177fac606eebe89ff06ecaa2ee41afb39948d5ee023cb6919e4d99c3b1b67e33
- evidence_id: taxonomy
  kind: database
  reference: source:uniprot:taxonomy-763407-json
  locator: https://rest.uniprot.org/taxonomy/763407.json — Taxon 763407
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: The reference strain matches the existing example. The young stalks in
    the images lack an explicit strain assignment.
  snapshot_sha256: 95b8991a33eb790798864f71aba2ed29d25d6dbb8b8589f492edc47c704448a8
- evidence_id: shakya2014web
  kind: primary_source
  reference: DOI:10.1128/EC.00203-13
  locator: https://journals.asm.org/doi/pdf/10.1128/ec.00203-13 — Preserved publisher
    text, strain provenance
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: The strain history distinguishes the natural isolate from a backcrossed
    line. The existing canonical example retains that qualification.
  snapshot_sha256: 9ad4550bbd89c08605f0833088ed29c4e168244489538f146f7b7443e97fbeb7
- evidence_id: floatpub
  kind: primary_source
  reference: DOI:10.1007/s00425-003-1145-x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=14605883&retmode=xml
    — Abstract, topography, physical estimates and curvature
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: The apical group of lipid globules is buoyant. Globule counts and curvature
    differed between groups that experienced different temperatures.
  snapshot_sha256: 2f7825de2359a9c366bed7d1f8fad67763ece677299e3a9ef81ead116114bc74
- evidence_id: youngpdf
  kind: primary_source
  reference: DOI:10.4161/cib.22291
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3642927.1/PMC3642927.1.pdf
    — Figures 1 to 3, pages 2 to 4
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: The sequence in Figure 2 starts at the bottom. The later arrows identify
    a cluster of vesicles. Figure 3 records the response to touch.
  snapshot_sha256: 257a5e66cb9278caf1103568bc34e4b6f33fe25f87fd43e4f8f3dd2c09b9ef14
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261216T171937Z-gravitropism-phycomyces-crystals/review.yaml
  locator: Prior full record review
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: The earlier review assessed the influence of crystal displacement on upward
    growth and explained the limits of the sequence and strain assignments.
  snapshot_sha256: 267b32c97c7892e0c8d6bbd3c040a212a6585ccb43957547b48cc2ae05212f69
- evidence_id: go
  kind: authority
  reference: Gene Ontology
  locator: GO:0005811, GO:0031887, GO:0031413, GO:0009590, GO:0009959 and GO:0071258
  accessed_at: '2026-12-20T02:41:03Z'
  support: supports
  summary: The aggregate, flotation of intracellular globules and gravity response
    have distinct scopes. The specific negative gravitropism term refers to plant
    parts.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: What does the trait cover?
  outcome: supported
  summary: Gravity can direct growth upward or downward. The fungal example shows
    upward bending. The wild-type polar angle comparison remains specific to its assay
    and strain.
  target_ids:
  - traitmech:000599
  evidence_ids:
  - angle2004med
  - rhizoid1999med
  - shakya2014web
  - taxonomy
- assessment_id: crystals
  area: graph
  topic: How strongly does settling explain curvature?
  outcome: supported
  summary: Tilt precedes crystal settling. Three strains lacking crystals still bend
    upward in stage 4, with a slower and smaller response. This supports a contribution
    while leaving the residual response unexplained. The two papers may report overlapping
    observations.
  target_ids:
  - traitmech:000599
  evidence_ids:
  - protein1999med
  - schimek1999med
  - earlier
- assessment_id: globules
  area: graph
  topic: What is established about the young stalk?
  outcome: supported
  summary: In stage 1 the globules belong to a buoyant subapical aggregate and redistribute
    upward after tilt. The first abstract reports about 50 µm below the apex and the
    later one specifies a center about 110 µm below it. The graph uses their shared
    subapical location. A temperature difference accompanies the comparison of curvature
    at different globule counts. The graph leaves out a causal link from this movement
    to bending.
  target_ids:
  - traitmech:000599
  evidence_ids:
  - schimek1999med
  - floatpub
  - stage2012xml
- assessment_id: images
  area: evidence
  topic: What do the arrowheads and time stamps show?
  outcome: supported
  summary: Figure 2 begins with the bottom frame and labels a vesicle cluster later
    in the series. Development could coincide with vacuolation. Figure 3 concerns
    touch. Neither the images nor the independent flux data establish a link from
    flotation to unequal growth.
  target_ids:
  - traitmech:000599
  evidence_ids:
  - youngpdf
  - stage2012xml
  - flux2012med
- assessment_id: precursor
  area: grounding
  topic: What does the OCTIN sequence represent?
  outcome: supported
  summary: The peptide evidence identifies a precursor of crystal proteins. Its reference
    taxon and intact sequence remain consistent with the previous assignment. The
    abbreviated strain designation in the paper leaves the exact experimental stock
    open.
  target_ids:
  - traitmech:000599
  evidence_ids:
  - octin2018pdf
  - octin2018xml
  - octinentry
  - taxonomy
- assessment_id: labels
  area: grounding
  topic: What terms match the new observations?
  outcome: supported
  summary: The terms examined specify a single droplet, motor transport, organismal
    buoyancy or molecular detection. The new nodes describe a group of globules and
    its observed redistribution, so each keeps a descriptive label.
  target_ids:
  - traitmech:000599
  evidence_ids:
  - go
  - floatpub
  - schimek1999med
- assessment_id: sources
  area: provenance
  topic: What was available?
  outcome: supported
  summary: The 1999 and 2004 claims about globules rely on indexed abstracts. The
    two versions of the 2013 study and those of the OCTIN paper each count once per
    study. The earlier strain history relies on a preserved text extraction.
  target_ids:
  - traitmech:000599
  evidence_ids:
  - schimek1999med
  - floatpub
  - youngpdf
  - stage2012xml
  - octin2018pdf
  - octin2018xml
  - shakya2014web
findings: []
actions: []
links:
- research/gravitropism-causal-sources-2026-12-20.json
- research/gravitropism-causal-research-2026-12-20.md
- history/records/gravitropism/2026-12-20T024147Z-codex-326479.yaml
- research/gravitropism-causal-sources-2026-12-16.json
- reviews/structured/20261216T171937Z-gravitropism-phycomyces-crystals/review.yaml
limitations:
- The reported subapical distances use different descriptions of the measured location.
  Only the 2004 abstract specifies the center.
- The temperature comparison leaves the separate effect of globule number on bending
  unresolved.
- Vacuolation may accompany normal development. The images do not track individual
  globules.
- The 1999 reports may describe overlapping experiments. The comparison of crystal-deficient
  strains concerns stage 4.
- The OCTIN sequence cannot resolve the difference between the printed strain designation
  and NRRL 1555. The stage 1 images lack a strain assignment.
- Indexed abstracts supply the 1999 flotation observation and the 2004 globule comparison.
  The publisher returned HTML previews for both requests.
- The link from movement of an inclusion to growth on opposite sides of the stalk
  remains open.
tags:
- microbiology
- fungi
- gravitropism
```
