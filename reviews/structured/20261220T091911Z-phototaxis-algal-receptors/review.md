# Light receptors and directional swimming in Chlamydomonas

- Review: 20261220T091911Z-phototaxis-algal-receptors
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-20T08:15:48Z
- Finished UTC: 2026-12-20T09:19:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The CC125 comparison supports two alternative receptor contributions to reorientation. The evidence does not assign a sign to every cell or make one receptor necessary across strains. The cyanobacterial Tax1 graph is unchanged.

## Scope And Provenance

Review the definition, the two species examples, both graphs, the five protein references and their supporting evidence.

Selection: The prior graph described a cyanobacterial response. Independent algal studies compare receptor abundance and swimming direction.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a3336e10d653cda911ecaeb08634d653cd519cf1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000588 | data/traits/physiology/phototaxis.yaml | maintained | phototaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000588 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000588 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000588 | All 24 excerpts matched archived article text. The printed immunoblots, orientation plots and stop responses were inspected separately. |
| candidate | passed | True | traitmech:000588 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000588 | The two rendered graphs and five protein examples agree with the record. Four additional grounded occurrences account for the changes to the exactness report. |
| committed-inputs | passed | True | traitmech:000588 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000588 | Four excerpts matched indexed abstracts. The other twenty were verified against JATS and PDF text. |
| Live UniProt comparison | passed | True | traitmech:000588 | All five proteins matched their accessions, taxa, status and versions. Both algal entries linked the specified structure to the cited article. |

## Scientific And Domain Assessments

### What counts as phototaxis?

identity: supported. Targets: traitmech:000588.

Swimming or surface movement must have a directional bias relative to illumination. In the algal observations, the sign can be positive or negative. A temporary stop or an isolated change of speed cannot establish the trait.

### Which evidence belongs to the earlier graph?

graph: supported. Targets: traitmech:000588.

The existing branch links the Tax1 proteins to directional migration. All twelve edges and three example citations match the original articles. The PCC-M context, Kazusa reference sequences and assay-specific protein constructs remain distinct.

### What supports the two receptor edges?

graph: supported. Targets: traitmech:000588.

The two single-receptor groups respond and the double loss group does not. The increase in ChR2 in the CC125 comparison limits transfer of a ChR1 requirement from cells with little ChR2.

### How is the behavioral endpoint measured?

evidence: supported. Targets: traitmech:000588.

The orientation signal from a suspension and the measurement of single-cell speed describe different responses. A separate paper measures headings relative to illumination. These measurements leave the sign of individual CC125 trajectories unresolved.

### What does the ChR1 example establish?

grounding: supported. Targets: traitmech:000588.

The native reference belongs to the source alga. Only a segment of ChR1 is represented in a composite chain that also contains part of ChR2. The swimming comparison supplies the functional evidence.

### What does the ChR2 example establish?

grounding: supported. Targets: traitmech:000588.

The two chains in the cited wild-type structure represent the amino-terminal segment of ChR2. That structure is distinct from the variant in the same paper. The expression host supplies no evidence of the algal phenotype.

### Which material was checked?

provenance: supported. Targets: traitmech:000588.

The retained articles, new article representations and registry files match their local records. The manifest distinguishes different representations of a single study. A pending publication receipt establishes only local registration.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| han2024xml | DOI:10.1093/femsml/uqae012; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11181946/fullTextXML — Results, protein comparisons and track measurements | supports | The biochemical observations describe phosphotransfer under the conditions tested. The cell comparisons measure the direction of motion. |
| han2022pdf | DOI:10.1111/mmi.14872; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fmmi.14872 — PDF page 9 | supports | The locus designations support the mapping of PixG and PixH to distinct native references. |
| pixL | source:uniprot:Q55443-json; https://rest.uniprot.org/uniprotkb/Q55443.json — Q55443, Kazusa protein reference | supports | The native kinase reference supplies a protein identity. The truncated kinase in the phosphotransfer assay is a separate construct. |
| pixH | source:uniprot:Q55447-json; https://rest.uniprot.org/uniprotkb/Q55447.json — Q55447, Kazusa protein reference | supports | The accession identifies PixH. The native sequence and the induced fusion are distinct. |
| pixG | source:uniprot:Q55448-json; https://rest.uniprot.org/uniprotkb/Q55448.json — Q55448, Kazusa protein reference | supports | The accession identifies PixG. The Kazusa reference does not authenticate a PCC-M cell. |
| copa | source:uniprot:Q93WP2-json; https://rest.uniprot.org/uniprotkb/Q93WP2.json — Q93WP2, entry 109, sequence 1 | supports | The algal reference has 712 residues. UniProt links positions 24–245 to chain A of 3UG9 and the Kato citation. |
| copb | source:uniprot:Q8RUT8-json; https://rest.uniprot.org/uniprotkb/Q8RUT8.json — Q8RUT8, entry 121, sequence 1 | supports | The algal reference has 737 residues. UniProt links positions 1–315 to both chains of 6EID and the Volkov citation. |
| uekipub | DOI:10.1073/pnas.1525538113; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=27122315&amp;retmode=xml — PubMed 27122315, abstract | supports | The authors report positive and negative phototaxis in Chlamydomonas reinhardtii. |
| cwpaper | DOI:10.1105/tpc.108.057919; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=18552201&amp;retmode=xml — PubMed 18552201, abstract | supports | Dependence on ChR1 was observed in cells with little ChR2. The other channel measurements use a separate expression system. |
| duopdf | DOI:10.1038/s41467-022-35018-6; https://pmc-oa-opendata.s3.amazonaws.com/PMC9700795.1/PMC9700795.1.pdf — Pages 4, 5 and 7, Figures 3, 4 and 6 | supports | The blots, reorientation traces and transient changes in swimming velocity concern different measurements in the same study. |
| katopub | DOI:10.1038/nature10870; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=22266941&amp;retmode=xml — PubMed 22266941, abstract | supports | The authors describe a crystal structure containing segments of both ChR1 and ChR2. |
| volkpub | DOI:10.1126/science.aan8862; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=29170206&amp;retmode=xml — PubMed 29170206, abstract | supports | The paper reports structures of ChR2 and of a variant. The graph uses the wild-type structure. |
| pdbone | source:rcsb:3UG9-structure-html; https://www.rcsb.org/structure/3UG9 — Macromolecules and expression system | supports | RCSB links the 333-residue composite chain to both algal accessions and names Spodoptera frugiperda as the expression system. |
| pdbtwo | source:rcsb:6EID-structure-html; https://www.rcsb.org/structure/6EID — Macromolecules and expression system | supports | The wild-type structure has two 315-residue chains and lists Leishmania tarentolae as the expression system. |
| journalxml | DOI:10.1038/s41467-022-35018-6; https://pmc-oa-opendata.s3.amazonaws.com/PMC9700795.1/PMC9700795.1.xml — Results and Discussion, Figures 3 and 4 | supports | Each single-receptor comparison retains a response. The CC125 background shows a large rise in ChR2 abundance after loss of ChR1. |
| chlamytaxon | source:uniprot:taxonomy:3055:json; https://rest.uniprot.org/taxonomy/3055.json — NCBI taxon 3055 and preferred name | supports | The algal reference proteins and the species description use the same taxon. This identifier does not designate the CC125 stock. |
| dssxml | DOI:10.1093/dnares/dss024; https://pmc-oa-opendata.s3.amazonaws.com/PMC3514855.1/PMC3514855.1.xml — Results, section 3.1 | supports | The comparison reports positive phototaxis in PCC-M and PCC-P and distinguishes PCC-N. |
| rgbxml | DOI:10.7554/elife.12620; https://cdn.elifesciences.org/articles/12620/elife-12620-v2.xml — Second version, first Results section and Figure 1 caption | supports | The same motile cells respond differently to projected gradients and oblique illumination. The latter elicited directional movement. |
| signhtml | DOI:10.1073/pnas.1525538113; https://pmc.ncbi.nlm.nih.gov/articles/PMC4868408/ — Results and Figure 2B–C caption | supports | The polar histograms score headings relative to illumination from one side. The sign of the response differs between comparison groups. |
| earlier | reviews/structured/20261210T122524Z-phototaxis-causal-graph/review.yaml; Prior Tax1 review | supports | The earlier review preserves the biochemical and native migration comparisons. |
| representation | reviews/structured/20261210T173235Z-process-regulation-grounding-followup/review.yaml; Predicate identifiers | supports | The predicate follow-up records the earlier adjustment to the representation of Tax1 effects. |

## Limits And Additional Notes

- Direction of travel was measured in a separate study from CC125 reorientation. The reported difference in receptor abundance precludes a single requirement across backgrounds.
- The earlier low-ChR2 study and the structural papers were checked as indexed abstracts. UniProt and RCSB supply chain and source context.
- The PDB structures cover fragments. Their expression hosts and study samples are not the algal cells used for the population response.
- Two failed full-text routes yielded no article bytes. The successful versions used here are the PMC JATS for Baidukova and the PMC HTML for Ueki. The structural pages and the article records serve different evidential roles.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T091911Z-phototaxis-algal-receptors
kind: record
repository: culturebotai/TraitMech
title: Light receptors and directional swimming in Chlamydomonas
started_at: '2026-12-20T08:15:48Z'
finished_at: '2026-12-20T09:19:11Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator matched the earlier and new excerpts, inspected
    the algal figures and checked both receptor references and their linked structures.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The CC125 comparison supports two alternative receptor contributions to reorientation.
  The evidence does not assign a sign to every cell or make one receptor necessary
  across strains. The cyanobacterial Tax1 graph is unchanged.
source:
  git_revision: a3336e10d653cda911ecaeb08634d653cd519cf1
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
    sha256: 1af2441e23e2a50a7c66a4ab0887b91fbd9129816c0b87c6c521f47070d66d7d
    role: context
  - path: app/dashboard/priority.json
    sha256: 30addcdb5487e341f1d968076fe9407f51da75bb19922883c02bea400fb17cc4
    role: context
  - path: app/discussions/data.js
    sha256: 0963eada296a8fcccfebe918989399b1dfdfab71af18f4cb7ce3b960a7333137
    role: context
  - path: data/traits/physiology/phototaxis.yaml
    sha256: 7fe86e54d3e3d4ceb21a2cd74b9af80a23ebdec6238fe50f76c03965256a046c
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
  - path: history/records/phototaxis/2026-12-20T081704Z-codex-0ee7ac.yaml
    sha256: 19a270caaa2eeb038bb4296b418e32bcdef236a2a4187f5ea9c82ba157d96fa9
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: a222cf4734f99717b50282d23a3e36bb2714b0828c005f7a5990e045e799e4c9
    role: context
  - path: pages/category/physiology.html
    sha256: c09458e4f5d7394c992ba29e560208bc2904e24855fb91eaf382353fab9a8eaf
    role: context
  - path: pages/data/traits.json
    sha256: a9e9169d2b1a3a90a94ed42ecaf98b7db1eb63a9c8bfc3d5cf8fcc2c3885bdd2
    role: context
  - path: pages/traits/physiology/phototaxis.html
    sha256: 2986692c50e23a18ceb5608f9e1cf29c9b4eb15dd8807ed14aef7f7228203df0
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9a8cb5e43891ca75991a3a79ac7284e08ef27943a4c5e0ba7e2861aa57ff079f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f98731c36eacfac3e0d6bb6d70d133820db348e69aa1035ae1a003443358c725
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 482eb94c49ef16a1914a797807b10fc0f6b34016440ff7d738612ee2607d1d5b
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 969bab97eb0126eff7568d3c64c3ae8c303a0d8b243f708d60f4ba8c14923e65
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: d15ae8d007ac2b1d9bfcbc0314714ea58ad9bbe4f37cf12195a3a8d95061c856
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9ceec23665b37a729188c6390b64e1946b501154136f42f336942b622a8be3d6
    role: context
  - path: research/phototaxis-causal-curation-2026-12-10.md
    sha256: 1082f855482d232fb461d1144cff427c604b3bf3d579b8f79426d0cd8ad8b8da
    role: context
  - path: research/phototaxis-causal-research-2026-12-20.md
    sha256: 92c4c57afc9b8801441f1adf6acabbbf003ccfe6cfe5e0da735580fba0ef397b
    role: context
  - path: research/phototaxis-causal-sources-2026-12-10.json
    sha256: ade99d9e584f1e1258380a5ffd5fd274418df82c6c7b2c8495a97f6638203ce4
    role: context
  - path: research/phototaxis-causal-sources-2026-12-20.json
    sha256: 05b029694d7a4174551f5f987ff9d36321c25ee07a083b3ecc06dc87a25a4d42
    role: context
  - path: reviews/structured/20261210T122524Z-phototaxis-causal-graph/review.yaml
    sha256: 6bc3c806e29b12db7b0fbef34e1f69f3d36d4938795614d0da077dbe99be094e
    role: context
  - path: reviews/structured/20261210T173235Z-process-regulation-grounding-followup/review.yaml
    sha256: dfcd11654e8d12ad4d4e9bff90465b37977a0edd4509f5d26753ba278b491511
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
  path: data/traits/physiology/phototaxis.yaml
  target_id: traitmech:000588
  label: phototaxis
  ownership_note: Check the algal receptor evidence independently of the retained
    cyanobacterial Tax1 branch.
scope:
  description: Review the definition, the two species examples, both graphs, the five
    protein references and their supporting evidence.
  selection: The prior graph described a cyanobacterial response. Independent algal
    studies compare receptor abundance and swimming direction.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000588
  exclusions:
  - target: An uninterrupted pathway from each receptor to the flagellum
    reason: The experiments support contributions to orientation without isolating
      all intervening signals.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000588
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000588
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All 24 excerpts matched archived article text. The printed immunoblots,
    orientation plots and stop responses were inspected separately.
  target_ids:
  - traitmech:000588
  command: uv run --offline python .temp/causal-20261210/verify_eyeswim_sources_v251.py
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
  - traitmech:000588
  command: uv run --offline python .temp/causal-20261210/check_photoreceptors_candidates_v257.py
    photoreceptors check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The two rendered graphs and five protein examples agree with the record.
    Four additional grounded occurrences account for the changes to the exactness
    report.
  target_ids:
  - traitmech:000588
  command: uv run --offline python .temp/causal-20261210/verify_photoreceptors_products_v257.py
    photoreceptors v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000588
  command: uv run --offline python .temp/causal-20261210/inspect_photoreceptors_final_v1.py
    photoreceptors v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Four excerpts matched indexed abstracts. The other twenty were verified
    against JATS and PDF text.
  target_ids:
  - traitmech:000588
  command: just verify-snippets --record .temp/causal-20261210/eyeswim-record-draft.yaml
    --out .temp/causal-20261210/eyeswim-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-entries
  name: Live UniProt comparison
  status: passed
  required: true
  summary: All five proteins matched their accessions, taxa, status and versions.
    Both algal entries linked the specified structure to the cited article.
  target_ids:
  - traitmech:000588
  command: just audit-uniprot --traits-dir .temp/causal-20261210/photoreceptors-joint-pilot251-candidates
    --out .temp/causal-20261210/eyeswim-canary-uniprot.tsv --accession Q55443,Q55447,Q55448,Q93WP2,Q8RUT8
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: han2024xml
  kind: primary_source
  reference: DOI:10.1093/femsml/uqae012
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11181946/fullTextXML
    — Results, protein comparisons and track measurements
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The biochemical observations describe phosphotransfer under the conditions
    tested. The cell comparisons measure the direction of motion.
  snapshot_sha256: 3b917d8a15e9f09a5f3873f96fde5cc8bb86b7bd27195e40808534390577ac07
- evidence_id: han2022pdf
  kind: primary_source
  reference: DOI:10.1111/mmi.14872
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fmmi.14872
    — PDF page 9
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The locus designations support the mapping of PixG and PixH to distinct
    native references.
  snapshot_sha256: 783181460afe0d077d76d293e8b394b31e7e7ace4e1760597c192f77139867cc
- evidence_id: pixL
  kind: database
  reference: source:uniprot:Q55443-json
  locator: https://rest.uniprot.org/uniprotkb/Q55443.json — Q55443, Kazusa protein
    reference
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The native kinase reference supplies a protein identity. The truncated
    kinase in the phosphotransfer assay is a separate construct.
  snapshot_sha256: adcfe84fe84a0938317254de8e20d6c9b3ac36217639641072d3f7f853aa6138
- evidence_id: pixH
  kind: database
  reference: source:uniprot:Q55447-json
  locator: https://rest.uniprot.org/uniprotkb/Q55447.json — Q55447, Kazusa protein
    reference
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The accession identifies PixH. The native sequence and the induced fusion
    are distinct.
  snapshot_sha256: 39ba214b3d4e78a04c7981741a4a9476d39b0618e50129b79ba6c980dc7fd0b5
- evidence_id: pixG
  kind: database
  reference: source:uniprot:Q55448-json
  locator: https://rest.uniprot.org/uniprotkb/Q55448.json — Q55448, Kazusa protein
    reference
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The accession identifies PixG. The Kazusa reference does not authenticate
    a PCC-M cell.
  snapshot_sha256: bb781ad7f87c72ddd45b90f97c16f283437560120c2a4b3d1401463fc5e645b6
- evidence_id: copa
  kind: database
  reference: source:uniprot:Q93WP2-json
  locator: https://rest.uniprot.org/uniprotkb/Q93WP2.json — Q93WP2, entry 109, sequence
    1
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The algal reference has 712 residues. UniProt links positions 24–245 to
    chain A of 3UG9 and the Kato citation.
  snapshot_sha256: d2121fc4afaa52e464bf8c14784ae46f5124eb60907003f21525ae150d90009e
- evidence_id: copb
  kind: database
  reference: source:uniprot:Q8RUT8-json
  locator: https://rest.uniprot.org/uniprotkb/Q8RUT8.json — Q8RUT8, entry 121, sequence
    1
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The algal reference has 737 residues. UniProt links positions 1–315 to
    both chains of 6EID and the Volkov citation.
  snapshot_sha256: 7307f9683f0e9a5c5e49bc3689bdf62811572095f11bf46a2a6375a5fb8cc121
- evidence_id: uekipub
  kind: primary_source
  reference: DOI:10.1073/pnas.1525538113
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=27122315&retmode=xml
    — PubMed 27122315, abstract
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The authors report positive and negative phototaxis in Chlamydomonas reinhardtii.
  snapshot_sha256: 2c7dbe42769fae320d5f79fad303f196fa755179e4d45be8f8d8abe66cea28cd
- evidence_id: cwpaper
  kind: primary_source
  reference: DOI:10.1105/tpc.108.057919
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18552201&retmode=xml
    — PubMed 18552201, abstract
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: Dependence on ChR1 was observed in cells with little ChR2. The other channel
    measurements use a separate expression system.
  snapshot_sha256: aaac95d751675d3f03f54ed59a596727fe0a35b9e3e0a97e81000f6ac429b9b2
- evidence_id: duopdf
  kind: primary_source
  reference: DOI:10.1038/s41467-022-35018-6
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9700795.1/PMC9700795.1.pdf
    — Pages 4, 5 and 7, Figures 3, 4 and 6
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The blots, reorientation traces and transient changes in swimming velocity
    concern different measurements in the same study.
  snapshot_sha256: a55fb3a275d1b7afbbdaba6bb9bd51477755187495bbc5afae9e2775b6c049fa
- evidence_id: katopub
  kind: primary_source
  reference: DOI:10.1038/nature10870
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22266941&retmode=xml
    — PubMed 22266941, abstract
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The authors describe a crystal structure containing segments of both ChR1
    and ChR2.
  snapshot_sha256: 6d8c948f08cd62721ccdfc1e676f64844e66c28be56532771f13f29bb65c0f44
- evidence_id: volkpub
  kind: primary_source
  reference: DOI:10.1126/science.aan8862
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29170206&retmode=xml
    — PubMed 29170206, abstract
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The paper reports structures of ChR2 and of a variant. The graph uses the
    wild-type structure.
  snapshot_sha256: 417841bd72c8d4af02857ca3f15a22899c1ca825cebe49d8d6054da3c3161ac9
- evidence_id: pdbone
  kind: database
  reference: source:rcsb:3UG9-structure-html
  locator: https://www.rcsb.org/structure/3UG9 — Macromolecules and expression system
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: RCSB links the 333-residue composite chain to both algal accessions and
    names Spodoptera frugiperda as the expression system.
  snapshot_sha256: 7009448f71d8ee5f8d84bac3a3de994494ec411e5b1048653963f319d8411551
- evidence_id: pdbtwo
  kind: database
  reference: source:rcsb:6EID-structure-html
  locator: https://www.rcsb.org/structure/6EID — Macromolecules and expression system
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The wild-type structure has two 315-residue chains and lists Leishmania
    tarentolae as the expression system.
  snapshot_sha256: 46125463321d65ab5e6c8f1b91bca64bd8359829290486977167d49f78825fa4
- evidence_id: journalxml
  kind: primary_source
  reference: DOI:10.1038/s41467-022-35018-6
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9700795.1/PMC9700795.1.xml
    — Results and Discussion, Figures 3 and 4
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: Each single-receptor comparison retains a response. The CC125 background
    shows a large rise in ChR2 abundance after loss of ChR1.
  snapshot_sha256: 56263da980055e05151a59a0d765c402f7576ddb3df4a9375c22e2592fb6c06b
- evidence_id: chlamytaxon
  kind: database
  reference: source:uniprot:taxonomy:3055:json
  locator: https://rest.uniprot.org/taxonomy/3055.json — NCBI taxon 3055 and preferred
    name
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The algal reference proteins and the species description use the same taxon.
    This identifier does not designate the CC125 stock.
  snapshot_sha256: 0be9844bd6667ea384bc979e24930541ec08ccd3595f0ef83d92ebd7bebac38b
- evidence_id: dssxml
  kind: primary_source
  reference: DOI:10.1093/dnares/dss024
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3514855.1/PMC3514855.1.xml
    — Results, section 3.1
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The comparison reports positive phototaxis in PCC-M and PCC-P and distinguishes
    PCC-N.
  snapshot_sha256: 60c3a35497bbd683d190888022b1fe8c547c01279c3fb278a374834f6af5346c
- evidence_id: rgbxml
  kind: primary_source
  reference: DOI:10.7554/elife.12620
  locator: https://cdn.elifesciences.org/articles/12620/elife-12620-v2.xml — Second
    version, first Results section and Figure 1 caption
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The same motile cells respond differently to projected gradients and oblique
    illumination. The latter elicited directional movement.
  snapshot_sha256: adf4bf66d273c7c39babf949bd70d6008a78196f592e80a34fe4d26e325645c5
- evidence_id: signhtml
  kind: primary_source
  reference: DOI:10.1073/pnas.1525538113
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4868408/ — Results and Figure
    2B–C caption
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The polar histograms score headings relative to illumination from one side.
    The sign of the response differs between comparison groups.
  snapshot_sha256: 48b82ad034976da49df1eff86a039af217def6e3872b66d32848362fb9629e38
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261210T122524Z-phototaxis-causal-graph/review.yaml
  locator: Prior Tax1 review
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The earlier review preserves the biochemical and native migration comparisons.
  snapshot_sha256: 6bc3c806e29b12db7b0fbef34e1f69f3d36d4938795614d0da077dbe99be094e
- evidence_id: representation
  kind: prior_review
  reference: reviews/structured/20261210T173235Z-process-regulation-grounding-followup/review.yaml
  locator: Predicate identifiers
  accessed_at: '2026-12-20T08:15:48Z'
  support: supports
  summary: The predicate follow-up records the earlier adjustment to the representation
    of Tax1 effects.
  snapshot_sha256: dfcd11654e8d12ad4d4e9bff90465b37977a0edd4509f5d26753ba278b491511
assessments:
- assessment_id: scope
  area: identity
  topic: What counts as phototaxis?
  outcome: supported
  summary: Swimming or surface movement must have a directional bias relative to illumination.
    In the algal observations, the sign can be positive or negative. A temporary stop
    or an isolated change of speed cannot establish the trait.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - rgbxml
  - uekipub
  - signhtml
  - duopdf
- assessment_id: cyanobacteria
  area: graph
  topic: Which evidence belongs to the earlier graph?
  outcome: supported
  summary: The existing branch links the Tax1 proteins to directional migration. All
    twelve edges and three example citations match the original articles. The PCC-M
    context, Kazusa reference sequences and assay-specific protein constructs remain
    distinct.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - earlier
  - representation
  - dssxml
  - han2024xml
  - han2022pdf
  - pixL
  - pixG
  - pixH
- assessment_id: receptors
  area: graph
  topic: What supports the two receptor edges?
  outcome: supported
  summary: The two single-receptor groups respond and the double loss group does not.
    The increase in ChR2 in the CC125 comparison limits transfer of a ChR1 requirement
    from cells with little ChR2.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - journalxml
  - duopdf
  - cwpaper
- assessment_id: response
  area: evidence
  topic: How is the behavioral endpoint measured?
  outcome: supported
  summary: The orientation signal from a suspension and the measurement of single-cell
    speed describe different responses. A separate paper measures headings relative
    to illumination. These measurements leave the sign of individual CC125 trajectories
    unresolved.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - duopdf
  - uekipub
  - signhtml
- assessment_id: first
  area: grounding
  topic: What does the ChR1 example establish?
  outcome: supported
  summary: The native reference belongs to the source alga. Only a segment of ChR1
    is represented in a composite chain that also contains part of ChR2. The swimming
    comparison supplies the functional evidence.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - chlamytaxon
  - copa
  - pdbone
  - katopub
  - journalxml
- assessment_id: second
  area: grounding
  topic: What does the ChR2 example establish?
  outcome: supported
  summary: The two chains in the cited wild-type structure represent the amino-terminal
    segment of ChR2. That structure is distinct from the variant in the same paper.
    The expression host supplies no evidence of the algal phenotype.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - chlamytaxon
  - copb
  - pdbtwo
  - volkpub
  - journalxml
- assessment_id: archive
  area: provenance
  topic: Which material was checked?
  outcome: supported
  summary: The retained articles, new article representations and registry files match
    their local records. The manifest distinguishes different representations of a
    single study. A pending publication receipt establishes only local registration.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - earlier
  - representation
  - journalxml
  - duopdf
  - signhtml
findings: []
actions: []
links:
- research/phototaxis-causal-sources-2026-12-20.json
- research/phototaxis-causal-research-2026-12-20.md
- history/records/phototaxis/2026-12-20T081704Z-codex-0ee7ac.yaml
- research/phototaxis-causal-sources-2026-12-10.json
- reviews/structured/20261210T122524Z-phototaxis-causal-graph/review.yaml
- reviews/structured/20261210T173235Z-process-regulation-grounding-followup/review.yaml
limitations:
- Direction of travel was measured in a separate study from CC125 reorientation. The
  reported difference in receptor abundance precludes a single requirement across
  backgrounds.
- The earlier low-ChR2 study and the structural papers were checked as indexed abstracts.
  UniProt and RCSB supply chain and source context.
- The PDB structures cover fragments. Their expression hosts and study samples are
  not the algal cells used for the population response.
- Two failed full-text routes yielded no article bytes. The successful versions used
  here are the PMC JATS for Baidukova and the PMC HTML for Ueki. The structural pages
  and the article records serve different evidential roles.
tags:
- microbiology
- algae
- phototaxis
```
