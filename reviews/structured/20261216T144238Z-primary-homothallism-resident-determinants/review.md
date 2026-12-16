# Resident mating determinants in two self-fertile fungi

- Review: 20261216T144238Z-primary-homothallism-resident-determinants
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T06:07:40Z
- Finished UTC: 2026-12-16T14:42:38Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Resident determinants support self-fertile development through distinct mechanisms in Phaffia and Aspergillus. The record separates receptor redundancy and homeodomain function in the yeast from the contributions of MatA and MatB in the mold.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a932064d83b647efc3dbea88bab4198b1b61d670.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000614 | data/traits/physiology/primary_homothallism.yaml | maintained | primary homothallism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000614 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000614 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000614 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000614 | Both rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000614 | The paired check verified 28 native files, one derived catalog extraction and 21 excerpt occurrences across the two records. |
| candidate-science | passed | True | traitmech:000614 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000614 | The live reference check passed for UniProtKB:C8VAU1. |
| first-abstract-request | failed | False | traitmech:000614 | A request timed out. The retry completed. |
| live-abstract-snippets | passed | False | traitmech:000614 | Two excerpts matched abstracts. The other 9 were checked against the original sources. |

## Scientific And Domain Assessments

### One genome and functional compatibility

identity: supported. Targets: traitmech:000614.

The definition requires a functional set of mating determinants without an obligatory switch. The biological criterion permits different gene organizations. The Sordaria comparison cautions against assuming a requirement for every mating gene.

### Receptor and homeodomain requirements

graph: supported. Targets: traitmech:000614.

Single receptor losses left sporulation possible. The double loss blocked it, and reintroduction of one receptor restored it. The HD1 comparison also showed loss and restoration. HD2 loss allowed residual activity. The graph leaves the order of these events and physical interactions open.

### Limits of the reproductive measures

evidence: supported. Targets: traitmech:000614.

Replicate plate counts in S3 support direction of change despite a discrepancy in a displayed mean and an interchange of panel references. The S2 crosses use a different design. The SPO11 comparison distinguishes viable progeny from basidium counts. The article uses inconsistent CBS numbers and identifies CBS 6938 in the experimental material.

### MatA and MatB in Aspergillus

graph: supported. Targets: traitmech:000614.

Paoletti and colleagues implicate both regulators. Loss and restoration of matA provide additional support. The recovery of spore formation varied with the location of the restoring copy. The occasional barren structures distinguish initiation from fertility.

### Reference protein and unassigned examples

grounding: supported. Targets: traitmech:000614.

The A4 proteome and locus support a MatA reference with a gene-model qualification. The candidate search in Phaffia and the reported accessions do not justify assigning a protein by similarity alone. The generic receptor class has separate support.

### Source coverage and record history

provenance: supported. Targets: traitmech:000614.

All 11 excerpts matched native sources. The manifest covers 24 files, with 13 locally imported with publication pending, 11 awaiting receipt verification. Each fungal record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.5598/imafungus.2015.06.01.13; https://pmc-oa-opendata.s3.amazonaws.com/PMC4500084.1/PMC4500084.1.xml — Section s2a | context_only | The review describes both mating-type determinants in one genome and allows linked and unlinked arrangements. Its Aspergillus example concerns self-fertile sexual development from a single haploid lineage. |
| source-2 | source:uniprot:UP000000560-AN4734-matAB-json; https://rest.uniprot.org/uniprotkb/search — Single returned entry | context_only | The query returned C8VAU1, an unreviewed 318-residue HMG-box protein under the gene name MAT2 and locus ANIA_04734. GeneID 2872531 and XP_050467652.1 provide additional locus identifiers. The search concerns FGSC A4, taxon 227321 and proteome UP000000560. |
| source-3 | source:uniprot:proteome-UP000000560-json; https://rest.uniprot.org/proteomes/UP000000560.json — Assembly and strain | context_only | Reference proteome UP000000560 derives from GCA_000011425.1 for FGSC A4, taxon 227321 within Aspergillus nidulans, taxon 162425. |
| source-4 | doi:10.1186/s12864-016-3244-7; https://pmc-oa-opendata.s3.amazonaws.com/PMC5103461.1/PMC5103461.1.xml — Table 1 | context_only | CBS 6938 corresponds to UCD 77-61, isolated from sap of birch stumps in Finland. The table gives a separate origin for CBS 7918, the type strain, and cites an earlier assembly for CBS 6938. |
| source-5 | source:pmc:PMC4915694-S3-Table-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/pgen.1006110.s010.pdf — Part A, five groups | supports | Reported means per plate were 905.0 for CBS 6938, 814.0 for ste3-1, 1142.7 for ste3-2, 13.7 for hd2 and 649.3 for spo11 deletion backgrounds. Only the HD2 comparison is marked significant among those contrasts. |
| source-6 | doi:10.1371/journal.pgen.1006110; https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/PMC4915694.1.pdf — Pages 5–9, 16–17, Figures 1 and 3 and Table 1 | supports | The locus diagrams, strain list and sporulation methods identify CBS 6938. Page 5 also uses CBS 6838 in population comparisons. The accession and strain context must accompany any claim about the experimental background. |
| source-7 | doi:10.1371/journal.pgen.1006110; https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/PMC4915694.1.xml — Introduction, Table 1 and strain sections | supports | The study addresses a yeast with compatible determinants in one genome. Table 1, assay methods and figure captions use CBS 6938. The prose also uses CBS 6838. The inconsistency affects strain inference. Draft scaffold separation alone cannot establish independent assortment. |
| source-8 | source:pmc:PMC4915694-S2-Table-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/pgen.1006110.s009.pdf — S2 Table | supports | The two cross comparisons give counts of 70, 38 and 21 versus 9, 0 and 2. The CBS 6938 value of 7,900 is a single estimate. The second cross produced few basidia. The ratio of the mean counts is about twelve, although page 12 describes a difference of two orders of magnitude. |
| source-9 | doi:10.1128/ec.00019-10; https://www.uni-goettingen.de/de/document/download/a343d8aa3ca6ea7528fe002c2281f0fb.pdf/60.pdf — Page 895 and Figure 1 | supports | The authors distinguish SmtA-3 from its relative with an HMG domain. The figure and accompanying text leave its domain unassigned. |
| source-10 | source:pmc:PMC4915694-S1-Fig-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/pgen.1006110.s001.pdf — Sexual reproduction | supports | Mother–bud conjugation, conjugation between independent cells and development without observed conjugation all lead to basidia and basidiospores in the diagram. Self-fertility therefore does not require one particular mode of cell fusion. |
| source-11 | source:uniprot:C8VAU1-json; https://rest.uniprot.org/uniprotkb/C8VAU1.json — Entry and sequence | context_only | C8VAU1 is an unreviewed, predicted 318-residue reference in UP000000560. Its MAT2 locus ANIA_04734 corresponds to the AN4734.3 locus that the study calls matA. Entry version 79 carries sequence version 1. |
| source-12 | source:interpro:IPR050140:json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050140/ — IPR050140 metadata | context_only | The SRY-related HMG-box family is broader than the MatA mating regulator of Aspergillus. The is_llm field is true. The cross-reference and family label support a scope comparison only. |
| source-13 | source:pmc:PMC3213371-795fig1-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/15dc/3213371/084cbe91bb49/795fig1.jpg — Locus and protein diagram | supports | The figure places matA between syg1 and apc5 and labels a nearby reverse-oriented 5S rRNA. It depicts a 1,851-nucleotide transcript and a 318-residue protein with an internal HMG box. |
| source-14 | source:pmc:PMC3213371-795fig2-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/15dc/3213371/e0f4d4b85a65/795fig2.jpg — Panels A–D | supports | The diagram scores fruiting bodies and ascospores separately. The deletion lacks both normal endpoints. The ectopic complement scores positive for both. The resident-locus complement scores positive for fruiting bodies and only partially positive for ascospores. |
| source-15 | source:pmc:PMC3213371-795fig3-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/15dc/3213371/810b892d3c3c/795fig3.jpg — Columns A–D | supports | Wild type and the ectopic complement show abundant mature structures and spore material. The deletion column shows Hülle cell clusters. The resident-locus complement shows a fruiting body with sparse material in the bottom field. This illustrates the reported distinction between fruiting and ascospore output. |
| source-16 | source:ncbi:gene-2872531-json; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — MAT2 locus | context_only | The FGSC A4 record links ANIA_04734 to AN4734.4 on chromosome III. The paper calls the locus AN4734.3 and reports three introns. The current summary lists four exons on NC_066259.1. |
| source-17 | doi:10.1534/genetics.111.131458; https://pmc.ncbi.nlm.nih.gov/articles/PMC3213371/ — Introduction and locus analysis | supports | Aspergillus nidulans carries matA and matB at separate loci and can both self-fertilize and outcross. The authors assign matA to the HMG-box locus AN4734.3 on chromosome III. Transcript measurements and locus numbers cannot authenticate the sequence in each strain. |
| source-18 | doi:10.1016/j.cub.2007.07.012; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract | supports | The authors report that a single Aspergillus nidulans genome contains both alpha and HMG determinants. Their expression supports normal sexual development and ascospore production. The authors distinguish balanced overexpression, expression correlations and the separate mpkB mutant. |
| source-19 | source:uniprot:phaffia-264483-proteinquery-json; https://rest.uniprot.org/uniprotkb/search — Search results | context_only | The response contained 18 homeodomain transcription factor records and 12 pheromone receptor records. All 30 were unreviewed and none linked a Proteomes or PDB entry. The four CBS 6938 protein accessions in S12 Table did not occur in the returned records. |
| source-20 | source:uniprot:phaffia-264483-refproteomes-json; https://rest.uniprot.org/proteomes/search — Results array | context_only | The search for Phaffia rhodozyma returned zero proteomes, consistent with the taxonomy entry at retrieval. |
| source-21 | source:uniprot:taxonomy-264483-json; https://rest.uniprot.org/taxonomy/264483.json — Strains and synonyms | context_only | UniProt lists CBS 6938 under Phaffia rhodozyma alongside ATCC 96594, BCRC 22365, JCM 9684 and VKM Y-2793. Xanthophyllomyces dendrorhous is a species synonym. |
| source-22 | source:pmc:PMC4915694-S12-Table-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/pgen.1006110.s019.pdf — CBS 6938 receptor and homeodomain rows | context_only | The authors assign STE3-1 to CED85384.1, STE3-2 to CED85379.1, HD1 to CDZ96688.1 and HD2 to CDZ96689.1. The table distinguishes these rows from partial sequences in other isolates. |
| source-23 | source:interpro:IPR001499:json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001499/ — Family IPR001499 | context_only | The entry denotes a family of fungal STE3-type pheromone receptors. It gives a taxon-independent identifier for the receptor node. |
| source-24 | source:pmc:PMC4915694-S6-Table-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/pgen.1006110.s013.pdf — Host strains | context_only | The bacterial and yeast interaction systems use Escherichia coli and Saccharomyces cerevisiae strains. These hosts are distinct from Phaffia cells scored for sporulation. |

## Limits And Additional Notes

- In Phaffia, receptor and precursor complementation supports a functional pairing. Direct binding and ordering relative to homeodomain activity remain open. The CBS 6938 identifier in the experimental material differs from CBS 6838 in a population discussion.
- Table S3 and the article use inconsistent panel labels. One reported mean differs from the arithmetic mean of its plate counts. The crosses in Table S2 address a separate question.
- In Aspergillus the position of the restoring copy affects recovery of fertility. A normal number of fruiting bodies can coexist with a shortfall in spore formation.
- UniProt C8VAU1 is a predicted protein in the A4 reference. The paper uses AN4734.3 and the database uses ANIA_04734.4. The locus correspondence cannot guarantee the sequence of an experimental allele.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T144238Z-primary-homothallism-resident-determinants
kind: record
repository: culturebotai/TraitMech
title: Resident mating determinants in two self-fertile fungi
started_at: '2026-12-16T06:07:40Z'
finished_at: '2026-12-16T14:42:38Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Resident determinants support self-fertile development through distinct mechanisms
  in Phaffia and Aspergillus. The record separates receptor redundancy and homeodomain
  function in the yeast from the contributions of MatA and MatB in the mold.
source:
  git_revision: a932064d83b647efc3dbea88bab4198b1b61d670
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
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
    sha256: 2f98f668d513192d625597869dbc206e81f6e05f48a2b1d2539ad55dbf5e4c29
    role: context
  - path: app/dashboard/priority.json
    sha256: 6fbd79654acda397ecad8740c892140704686713a4289cc7da9458b0d4ea0837
    role: context
  - path: app/discussions/data.js
    sha256: fbb23d3d17d8b6c0f801c4023229c8d73951e702dd1aff5407a1c0eaf74b24ca
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/homothallism.yaml
    sha256: c9efcbf7fbc470987c5abbd811cf9292e4f5b7d49542f57cc43ce25be8856abb
    role: context
  - path: data/traits/physiology/mating_type_switching.yaml
    sha256: a03cf6e05c0ce9144e25510925d21ff4a2e64ecda196983383bb9af36949e2d8
    role: context
  - path: data/traits/physiology/primary_homothallism.yaml
    sha256: d300db7a0f308f5cd63b0530126586f0de4bbab4e8ac63b9ca3d4165c0796543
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
  - path: history/records/homothallism/2026-10-05T012553Z-codex-d0c991.yaml
    sha256: 10a917e9e095a57d5036be2020710e930e17235a11980de03e8514ce86b889a0
    role: context
  - path: history/records/primary_homothallism/2026-10-05T055323Z-codex-7ef1df.yaml
    sha256: 31e2b20a887e6ec635e39d651f114255444957de5e4957a5caa1b194c5d9e021
    role: context
  - path: history/records/primary_homothallism/2026-12-16T135631Z-codex-460f8f.yaml
    sha256: b001f36731a4705739863435153084da587998e652e29a2b5f9ac7d2e2a0bcd2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 32f68928f1afb20aa870b612aaad61f4646c6258ffb91639e151b507b0ebd87b
    role: context
  - path: pages/category/physiology.html
    sha256: 5d839748ace52671be94e648a49242211732ec5c7d7a2f08aa385740171f555e
    role: context
  - path: pages/data/traits.json
    sha256: f56fa02ae8dbf4a425e0c8347f8cc07973873454107819547a46d9bfaacd896d
    role: context
  - path: pages/traits/physiology/primary_homothallism.html
    sha256: 19b7927e12c2f8449ce371869ca2569225054c84dcb8c34fe2a7652938f4cc97
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 56240271ac9ff52ead198046c9260171a51b1ce89047cb28f8faa7d80a57229b
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0d34e49ec63d81a75fe60fb6155e846d6a4a4c300ceb9f87df9284279e42d49b
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 40f4c5c8526d47f2ca3552cbf45f172e6975ea46159ee4e5fe2871350f503af5
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 594bf2bb3ce95160d600e9c8c38ed02ccd3e9c85c6cd94c3ee9db0b8eb5aa8c4
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9846beb33468eeeb226e8db3630787191023385cb0f34740fccc8e983813996e
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 8657b2b05beaf252cc4973348fb65e32e988580f12a65e6e83b581897057319f
    role: context
  - path: research/mating_type_switching-causal-research-2026-12-15.md
    sha256: dd382d789b418464e21b1c2aef302e5e54c61895be36397fd65795f9008a7f20
    role: context
  - path: research/mating_type_switching-causal-sources-2026-12-15.json
    sha256: a716e56b6440d3b0ec1be1be8542950975f3ff266e6575999f3da71cb43b3837
    role: context
  - path: research/primary_homothallism-causal-research-2026-12-16.md
    sha256: 86f966989d1c56e23f9b8543cadb46d36eba13fd0f73b85f72bb515043dd85f9
    role: context
  - path: research/primary_homothallism-causal-sources-2026-12-16.json
    sha256: efd648dec207288eb97d36c12cfa9dcf94f6e75711493138496732ffe198ea7b
    role: context
  - path: research/traits/morphology/carotenoid_pigmentation-deep-research-falcon.md
    sha256: 6b94d49b98f63fa704ef7e1b8804e8081e2a74e7bec1bf0b9bb9b83dee9ba4b0
    role: context
  - path: research/traits/morphology/pink_pigmented-deep-research-falcon.md
    sha256: b96e0a4c72caaf483ebe898cff0f826ca8142f75ab344a939d3369ab81dcbfb0
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_homothallism_trait.py
    sha256: 55ca1485df9740901e4dbb53824e1dc42389929fdd43bb2914bdd2983bcc05b9
    role: context
  - path: scripts/add_primary_homothallism_trait.py
    sha256: 15b06acbcce1337c76de4458c56c58d3c4ae731129f71edf44667989916a6141
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/primary_homothallism.yaml
  target_id: traitmech:000614
  label: primary homothallism
  ownership_note: Assess co-resident mating determinants, basidium formation and spore
    viability in a self-fertile yeast.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000614
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: Direct binding, molecular order and sequence identity of all experimental
      alleles remain outside the evidence.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000614
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000614
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000614
  command: uv run --offline python .temp/causal-20261210/inspect_selfing_final_v1.py
    selfing v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Both rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000614
  command: uv run --offline python .temp/causal-20261210/verify_selfing_products_v1.py
    selfing v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 28 native files, one derived catalog extraction
    and 21 excerpt occurrences across the two records.
  target_ids:
  - traitmech:000614
  command: uv run --offline python .temp/causal-20261210/verify_selfing_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - traitmech:000614
  command: uv run --offline python .temp/causal-20261210/check_selfing_candidates_v1.py
    selfing check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:C8VAU1.
  target_ids:
  - traitmech:000614
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/phom-canary --out .temp/causal-20261210/phom-canary-uniprot.tsv
    --accession C8VAU1
  exit_code: 0
  expected_exit_code: 0
- check_id: first-abstract-request
  name: first-abstract-request
  status: failed
  required: false
  summary: A request timed out. The retry completed.
  target_ids:
  - traitmech:000614
  command: just verify-snippets --record .temp/causal-20261210/phom-record-draft.yaml
    --out .temp/causal-20261210/phom-live-snippets.tsv --delay 3
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: live-abstract-snippets
  status: passed
  required: false
  summary: Two excerpts matched abstracts. The other 9 were checked against the original
    sources.
  target_ids:
  - traitmech:000614
  command: just verify-snippets --record .temp/causal-20261210/phom-record-draft.yaml
    --out .temp/causal-20261210/phom-live-snippets-v2.tsv --delay 8
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: doi:10.5598/imafungus.2015.06.01.13
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4500084.1/PMC4500084.1.xml
    — Section s2a
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: The review describes both mating-type determinants in one genome and allows
    linked and unlinked arrangements. Its Aspergillus example concerns self-fertile
    sexual development from a single haploid lineage.
  snapshot_sha256: d5fe6f50195584a1f15ab1c7344f58bcd149eaf5ce7aabb5c88118fdf6d13f8f
- evidence_id: source-2
  kind: database
  reference: source:uniprot:UP000000560-AN4734-matAB-json
  locator: https://rest.uniprot.org/uniprotkb/search — Single returned entry
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: The query returned C8VAU1, an unreviewed 318-residue HMG-box protein under
    the gene name MAT2 and locus ANIA_04734. GeneID 2872531 and XP_050467652.1 provide
    additional locus identifiers. The search concerns FGSC A4, taxon 227321 and proteome
    UP000000560.
  snapshot_sha256: 19ac87656d10e0b882f07148abebfeb4ec0213b40563cf19f87da99033b26262
- evidence_id: source-3
  kind: database
  reference: source:uniprot:proteome-UP000000560-json
  locator: https://rest.uniprot.org/proteomes/UP000000560.json — Assembly and strain
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: Reference proteome UP000000560 derives from GCA_000011425.1 for FGSC A4,
    taxon 227321 within Aspergillus nidulans, taxon 162425.
  snapshot_sha256: 86b0e99765e5df8f81dacc41c10043d3511b7ea6540c5cf71638a82336553e42
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1186/s12864-016-3244-7
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5103461.1/PMC5103461.1.xml
    — Table 1
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: CBS 6938 corresponds to UCD 77-61, isolated from sap of birch stumps in
    Finland. The table gives a separate origin for CBS 7918, the type strain, and
    cites an earlier assembly for CBS 6938.
  snapshot_sha256: 4c33af4f530f1f51fb558d97a65fafcb730047adef66a1623d0290e6bf91b4ad
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:PMC4915694-S3-Table-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/pgen.1006110.s010.pdf
    — Part A, five groups
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: supports
  summary: Reported means per plate were 905.0 for CBS 6938, 814.0 for ste3-1, 1142.7
    for ste3-2, 13.7 for hd2 and 649.3 for spo11 deletion backgrounds. Only the HD2
    comparison is marked significant among those contrasts.
  snapshot_sha256: c1e88f6f6f017b0096cb108a9cfce48bfabe5e9879e3f5df5f90e3d4cb4cec90
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1006110
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/PMC4915694.1.pdf
    — Pages 5–9, 16–17, Figures 1 and 3 and Table 1
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: supports
  summary: The locus diagrams, strain list and sporulation methods identify CBS 6938.
    Page 5 also uses CBS 6838 in population comparisons. The accession and strain
    context must accompany any claim about the experimental background.
  snapshot_sha256: 22e67d090f4596fac13b5f8a0d00bf64c32ae75a2edb339eac487b5ec2ae8f41
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1006110
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/PMC4915694.1.xml
    — Introduction, Table 1 and strain sections
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: supports
  summary: The study addresses a yeast with compatible determinants in one genome.
    Table 1, assay methods and figure captions use CBS 6938. The prose also uses CBS
    6838. The inconsistency affects strain inference. Draft scaffold separation alone
    cannot establish independent assortment.
  snapshot_sha256: b60434518b69f9a3c5b89f27c69c449adedeb8ee18f65df69efc957dbbf035ae
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:PMC4915694-S2-Table-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/pgen.1006110.s009.pdf
    — S2 Table
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: supports
  summary: The two cross comparisons give counts of 70, 38 and 21 versus 9, 0 and
    2. The CBS 6938 value of 7,900 is a single estimate. The second cross produced
    few basidia. The ratio of the mean counts is about twelve, although page 12 describes
    a difference of two orders of magnitude.
  snapshot_sha256: 329ccaa066aa1b9d5c73efdb76ef4189a5528775523a6e4a202d2def70e299cf
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1128/ec.00019-10
  locator: https://www.uni-goettingen.de/de/document/download/a343d8aa3ca6ea7528fe002c2281f0fb.pdf/60.pdf
    — Page 895 and Figure 1
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: supports
  summary: The authors distinguish SmtA-3 from its relative with an HMG domain. The
    figure and accompanying text leave its domain unassigned.
  snapshot_sha256: 915e8daadb7e9aa0c8ee70ed7d4e8f48879825d546fd68245933b076c82d882f
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:PMC4915694-S1-Fig-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/pgen.1006110.s001.pdf
    — Sexual reproduction
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: supports
  summary: Mother–bud conjugation, conjugation between independent cells and development
    without observed conjugation all lead to basidia and basidiospores in the diagram.
    Self-fertility therefore does not require one particular mode of cell fusion.
  snapshot_sha256: 5c2325b494e067cbeb8d2eef96d555a0c54bb5516901a8b1ddd489f454c09265
- evidence_id: source-11
  kind: database
  reference: source:uniprot:C8VAU1-json
  locator: https://rest.uniprot.org/uniprotkb/C8VAU1.json — Entry and sequence
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: C8VAU1 is an unreviewed, predicted 318-residue reference in UP000000560.
    Its MAT2 locus ANIA_04734 corresponds to the AN4734.3 locus that the study calls
    matA. Entry version 79 carries sequence version 1.
  snapshot_sha256: ca4cf37bad01aa402904c65b273445f4291cc19f7ba4b72a9b6dd266b248e3b7
- evidence_id: source-12
  kind: database
  reference: source:interpro:IPR050140:json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050140/ — IPR050140
    metadata
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: The SRY-related HMG-box family is broader than the MatA mating regulator
    of Aspergillus. The is_llm field is true. The cross-reference and family label
    support a scope comparison only.
  snapshot_sha256: 6115da415c851d3abd29a5169b4c77387e0a78f18be34f33ce29f3e9f51628f7
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:PMC3213371-795fig1-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/15dc/3213371/084cbe91bb49/795fig1.jpg
    — Locus and protein diagram
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: supports
  summary: The figure places matA between syg1 and apc5 and labels a nearby reverse-oriented
    5S rRNA. It depicts a 1,851-nucleotide transcript and a 318-residue protein with
    an internal HMG box.
  snapshot_sha256: 1079286b84bc4b727d47f9b056e0c1a335a543ded289f94d016b2741947505d9
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:PMC3213371-795fig2-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/15dc/3213371/e0f4d4b85a65/795fig2.jpg
    — Panels A–D
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: supports
  summary: The diagram scores fruiting bodies and ascospores separately. The deletion
    lacks both normal endpoints. The ectopic complement scores positive for both.
    The resident-locus complement scores positive for fruiting bodies and only partially
    positive for ascospores.
  snapshot_sha256: 16744c443760ddeada19d1486cfae01ca423314f2c004dc9a61cf5c65a217352
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:PMC3213371-795fig3-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/15dc/3213371/810b892d3c3c/795fig3.jpg
    — Columns A–D
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: supports
  summary: Wild type and the ectopic complement show abundant mature structures and
    spore material. The deletion column shows Hülle cell clusters. The resident-locus
    complement shows a fruiting body with sparse material in the bottom field. This
    illustrates the reported distinction between fruiting and ascospore output.
  snapshot_sha256: 6ac8576a0024914f0566f8174e2698379379b6875cc97441f3f93b02f8c7b717
- evidence_id: source-16
  kind: database
  reference: source:ncbi:gene-2872531-json
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — MAT2 locus
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: The FGSC A4 record links ANIA_04734 to AN4734.4 on chromosome III. The
    paper calls the locus AN4734.3 and reports three introns. The current summary
    lists four exons on NC_066259.1.
  snapshot_sha256: 29cff45cddb1cdb0c57d5222805760818083398c818cd7f199fc5fc7df6fd81d
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.1534/genetics.111.131458
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3213371/ — Introduction and locus
    analysis
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: supports
  summary: Aspergillus nidulans carries matA and matB at separate loci and can both
    self-fertilize and outcross. The authors assign matA to the HMG-box locus AN4734.3
    on chromosome III. Transcript measurements and locus numbers cannot authenticate
    the sequence in each strain.
  snapshot_sha256: 8f1e782d451bfe8ac941d7ff208f7c7fc85277d6f1e4710e14b13f637b7ecb7f
- evidence_id: source-18
  kind: primary_source
  reference: doi:10.1016/j.cub.2007.07.012
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: supports
  summary: The authors report that a single Aspergillus nidulans genome contains both
    alpha and HMG determinants. Their expression supports normal sexual development
    and ascospore production. The authors distinguish balanced overexpression, expression
    correlations and the separate mpkB mutant.
  snapshot_sha256: aea0f77952393d9e401b6fe7d1874caccf8847df5ed8ada7db50478a1a153c83
- evidence_id: source-19
  kind: database
  reference: source:uniprot:phaffia-264483-proteinquery-json
  locator: https://rest.uniprot.org/uniprotkb/search — Search results
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: The response contained 18 homeodomain transcription factor records and
    12 pheromone receptor records. All 30 were unreviewed and none linked a Proteomes
    or PDB entry. The four CBS 6938 protein accessions in S12 Table did not occur
    in the returned records.
  snapshot_sha256: 78defab677b480d3c8ec83330147b2dcca8a4da09ac500b6119df47bc3a80286
- evidence_id: source-20
  kind: database
  reference: source:uniprot:phaffia-264483-refproteomes-json
  locator: https://rest.uniprot.org/proteomes/search — Results array
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: The search for Phaffia rhodozyma returned zero proteomes, consistent with
    the taxonomy entry at retrieval.
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-21
  kind: database
  reference: source:uniprot:taxonomy-264483-json
  locator: https://rest.uniprot.org/taxonomy/264483.json — Strains and synonyms
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: UniProt lists CBS 6938 under Phaffia rhodozyma alongside ATCC 96594, BCRC
    22365, JCM 9684 and VKM Y-2793. Xanthophyllomyces dendrorhous is a species synonym.
  snapshot_sha256: 2920df9e070103284a59a67e63ee29b8483d08e41e0ff14ee09c5bd47db692d5
- evidence_id: source-22
  kind: primary_source
  reference: source:pmc:PMC4915694-S12-Table-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/pgen.1006110.s019.pdf
    — CBS 6938 receptor and homeodomain rows
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: The authors assign STE3-1 to CED85384.1, STE3-2 to CED85379.1, HD1 to CDZ96688.1
    and HD2 to CDZ96689.1. The table distinguishes these rows from partial sequences
    in other isolates.
  snapshot_sha256: b99ce07371af43615e4af39f7a4a875be1dbc17f504e8f60974f209bcca07967
- evidence_id: source-23
  kind: database
  reference: source:interpro:IPR001499:json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001499/ — Family IPR001499
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: The entry denotes a family of fungal STE3-type pheromone receptors. It
    gives a taxon-independent identifier for the receptor node.
  snapshot_sha256: 658564fcdcf5aef37c20a200f09cb7cb5b0c2f61383418fb60115b09422c3f6c
- evidence_id: source-24
  kind: primary_source
  reference: source:pmc:PMC4915694-S6-Table-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/pgen.1006110.s013.pdf
    — Host strains
  accessed_at: '2026-12-16T13:55:01.808930Z'
  support: context_only
  summary: The bacterial and yeast interaction systems use Escherichia coli and Saccharomyces
    cerevisiae strains. These hosts are distinct from Phaffia cells scored for sporulation.
  snapshot_sha256: ccdc1dc5f64f19d7bec04841a9ab03d7a5ebc55fb59a405ba71828d86c7fa351
assessments:
- assessment_id: definition
  area: identity
  topic: One genome and functional compatibility
  outcome: supported
  summary: The definition requires a functional set of mating determinants without
    an obligatory switch. The biological criterion permits different gene organizations.
    The Sordaria comparison cautions against assuming a requirement for every mating
    gene.
  target_ids:
  - traitmech:000614
  evidence_ids:
  - source-1
  - source-7
  - source-9
- assessment_id: receptors
  area: graph
  topic: Receptor and homeodomain requirements
  outcome: supported
  summary: Single receptor losses left sporulation possible. The double loss blocked
    it, and reintroduction of one receptor restored it. The HD1 comparison also showed
    loss and restoration. HD2 loss allowed residual activity. The graph leaves the
    order of these events and physical interactions open.
  target_ids:
  - traitmech:000614
  evidence_ids:
  - source-7
  - source-6
  - source-8
  - source-5
- assessment_id: counts
  area: evidence
  topic: Limits of the reproductive measures
  outcome: supported
  summary: Replicate plate counts in S3 support direction of change despite a discrepancy
    in a displayed mean and an interchange of panel references. The S2 crosses use
    a different design. The SPO11 comparison distinguishes viable progeny from basidium
    counts. The article uses inconsistent CBS numbers and identifies CBS 6938 in the
    experimental material.
  target_ids:
  - traitmech:000614
  evidence_ids:
  - source-5
  - source-8
  - source-10
  - source-7
  - source-24
  - source-4
- assessment_id: ascomycete
  area: graph
  topic: MatA and MatB in Aspergillus
  outcome: supported
  summary: Paoletti and colleagues implicate both regulators. Loss and restoration
    of matA provide additional support. The recovery of spore formation varied with
    the location of the restoring copy. The occasional barren structures distinguish
    initiation from fertility.
  target_ids:
  - traitmech:000614
  evidence_ids:
  - source-18
  - source-17
  - source-13
  - source-14
  - source-15
- assessment_id: identity
  area: grounding
  topic: Reference protein and unassigned examples
  outcome: supported
  summary: The A4 proteome and locus support a MatA reference with a gene-model qualification.
    The candidate search in Phaffia and the reported accessions do not justify assigning
    a protein by similarity alone. The generic receptor class has separate support.
  target_ids:
  - traitmech:000614
  evidence_ids:
  - source-16
  - source-11
  - source-12
  - source-2
  - source-3
  - source-22
  - source-19
  - source-20
  - source-21
  - source-23
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 11 excerpts matched native sources. The manifest covers 24 files, with
    13 locally imported with publication pending, 11 awaiting receipt verification.
    Each fungal record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000614
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
  - source-19
  - source-20
  - source-21
  - source-22
  - source-23
  - source-24
findings: []
actions: []
links:
- research/primary_homothallism-causal-sources-2026-12-16.json
- research/primary_homothallism-causal-research-2026-12-16.md
- history/records/primary_homothallism/2026-12-16T135631Z-codex-460f8f.yaml
limitations:
- In Phaffia, receptor and precursor complementation supports a functional pairing.
  Direct binding and ordering relative to homeodomain activity remain open. The CBS
  6938 identifier in the experimental material differs from CBS 6838 in a population
  discussion.
- Table S3 and the article use inconsistent panel labels. One reported mean differs
  from the arithmetic mean of its plate counts. The crosses in Table S2 address a
  separate question.
- In Aspergillus the position of the restoring copy affects recovery of fertility.
  A normal number of fruiting bodies can coexist with a shortfall in spore formation.
- UniProt C8VAU1 is a predicted protein in the A4 reference. The paper uses AN4734.3
  and the database uses ANIA_04734.4. The locus correspondence cannot guarantee the
  sequence of an experimental allele.
tags:
- microbiology
- fungal-reproduction
- primary-homothallism
- primary-evidence
```
