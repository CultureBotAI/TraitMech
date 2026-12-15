# Negative autotropism: separate Ste12 and Tmk1 contributions

- Review: 20261215T060412Z-negative-autotropism-ste12-tmk1-contributions
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-15T04:54:15Z
- Finished UTC: 2026-12-15T06:04:12Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess separate Ste12 and Tmk1 contributions to hyphal avoidance, with qualitative sampling, growth/network confounds and reference-strain boundaries.

## Scope And Provenance

Whole record, four nodes and three edges, one qualified protein reference and organism example, three root evidence items, discussions, histories and affected products.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2f0d09bb8f46bd0ac7e5cec5452fabe47e01dac9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000603 | data/traits/physiology/negative_autotropism.yaml | maintained | negative autotropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000603 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000603 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000603 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000603 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000603 | Nine native objects, actual library receipts and seven literal excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000603 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000603 | One qualified unreviewed Ste12 reference passed the live audit with explicit historical construct limits. |
| Bounded live abstract comparison | passed | True | traitmech:000603 | The tool completed with exit0: two VERIFIED, four NOT_IN_ABSTRACT and one UNRESOLVED excerpt. The inconclusive checks are preserved; retained originals independently verify all seven excerpts. |

## Scientific And Domain Assessments

### Directional avoidance is separate from arrest and retreat

identity: supported. Targets: traitmech:000603.

The unchanged definition concerns same-species-directed growth away. The 2025 retrospective study distinguishes lateral diversion, head-on arrest/retreat and possible directional memory. Table2 qualitative categories are not replication counts. The 1968 original abstract concerns germ-tube emergence, substrate dependence and distinct germination timing. Neither paper establishes a universal inhibitory cue or oxygen mechanism. Current text checks and historical image checks are distinguished.

### Deletion and homologous rescue support edge0

graph: supported. Targets: traitmech:000603.

Native avoidance Results and original Figure4A compare parental P1, the selected ste12 deletion and homologously complemented C2. FigureS1 supports the reported deletion/complementation genotype and transcript controls. One stable homologous null from twenty transformants is not twenty independent phenotype replicates. Rich-medium extension is reported as similar, but branching, development, fusion/network and nutrient-transport alternatives remain. The edge is a qualified genetic contribution.

### A separate deletion comparison supports edge1 with stronger confounding

graph: supported. Targets: traitmech:000603.

The reported tmk1 deletion also loses avoidance and forms aggregates in Figure4A. Its broader growth defects remain explicit. The Ste12 rescue and FigureS1 controls are not Tmk1 rescue or genotype confirmation. The prior construction source was not newly inspected. Shared phenotypes and Figure9 do not establish direct phosphorylation, epistasis or a causal Tmk1-to-Ste12 order.

### Growth away from neighbors realizes edge2

graph: supported. Targets: traitmech:000603.

Original Figure4A and its native Results describe peripheral hyphae growing away from neighbors. This realizes the record definition by curator interpretation and is not another molecular perturbation. Qualitative microscopy supplies no trajectory-level effect size or independently specified biological-replicate count. Nylon-fiber attachment in Figure4B, host coiling, fusion, branching alone and faster growth are separate readouts.

### IMI206040 sequence reference remains distinct from P1 assays

grounding: supported. Targets: traitmech:000603.

Current G9P4E0 is an unreviewed 672-residue TRIATDRAFT_29631 reference, entry58/sequence1, taxon452589 and proteomeUP000005426. The full native query result equals the exact current entry. Original Figure1 explicitly labels IMI206040. The study experiments use P1/ATCC74058; neither exact allele equality nor phenotype transfer to IMI206040/ATCC20476 is asserted. Preliminary-WGS and inferred-homology cautions remain.

### Family identity and species example have bounded roles

grounding: supported. Targets: traitmech:000603.

IPR052127 supplies whole-family identity distinct from STE_N domains. Its description is AI-generated and unchecked and supplies no causal support. Automatic PMK1/MSB2 and yeast-complex annotations do not establish the represented mechanism. Tmk1 retains a reviewed whole-protein label without an exact accession. Native taxonomy confirms species63577 above reference strain452589; the canonical example concerns parental P1 assays at species level.

### Native image controls, discrepancies and legacy limits remain explicit

evidence: supported. Targets: traitmech:000603.

Original Figures1,2,4,9 and all four FigureS1 panels were inspected. Selected Methods and Results and complete Discussion were read without claiming comprehensive article coverage. Preserve 5141-kb prose versus5141-bp genotype labels and differing GABA Results/Discussion statements; no GABA edge is selected. The 2025 ro-1 comparison is not a sequence-verified dynein mechanism, and its original prior datasets and current movies remain uninspected. The 1968 source remains abstract-only.

### Guarded curation and actual publication states

provenance: supported. Targets: traitmech:000603.

Nine native objects represent three primary publications and reference databases, including one reused original abstract registration. Seven literal excerpts, source hashes and actual receipts were checked; receipt states are {'pending': 9}. Pending imports are not shared and get failures do not establish remote absence. Guarded mutation, append-only history, maintained regeneration, live protein validation and full QC at the exact source commit passed. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.3390/biomimetics10050287; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12109565/fullTextXML | supports | Read native identity, license, abstract, complete Methods, section3.2 retrospective selection, section3.4.1 negative autotropism, native Table2 text, Conclusions and relevant reference identities. Figure5/Table2 pixels remain the earlier record inspection; current movies, raw data, original prior datasets and supplementary methods were not inspected. |
| source-2 | doi:10.1371/journal.pone.0111636; https://journals.plos.org/plosone/article/file | supports | Read native identity, license and abstract; complete Cultivation, Molecular techniques/mutant generation and Microscopic analyses Methods; Ste12 characteristics, mutant generation and negative-autotropism Results; entire Discussion and original FigureS1 caption. Main Figures1/2/4/9 captions and Table1 were read in those sections. Original figure pixels remain pending; other Results/Methods and raw data were not comprehensively reanalyzed. |
| source-3 | doi:10.1371/journal.pone.0111636; https://journals.plos.org/plosone/article/file | supports | Validated 16-page native PDF identity against JATS and visually read original Figures1,2,4,9 with captions and adjacent text on pages4,5,9,14. Other main figure pixels were not inspected; no raw microscopy, trajectory or statistical reanalysis. |
| source-4 | source:plos:10.1371/journal.pone.0111636:genotype-s1-tiff; https://journals.plos.org/plosone/article/file | supports | Visually inspected all four panels of the original TIFF and read the complete native JATS caption. Rendering used MuPDF without inferential image enhancement; no raw-band quantification or independent sequencing. |
| source-5 | source:uniprot:negauto:ste12-reference-query; https://rest.uniprot.org/uniprotkb/search | context_only | Read the sole returned native entry identity, gene, taxon, sequence/version and cross-references. This is a bounded discovery response; the exact-entry, family and taxonomy endpoints require separate checks. The native query used size=25; exact request parameters remain in the original acquisition and assessment. |
| source-6 | source:uniprot:G9P4E0:json; https://rest.uniprot.org/uniprotkb/G9P4E0.json | context_only | Read the complete exact-entry JSON, including comments, preliminary-WGS caution, features, reference provenance, amino-acid sequence and cross-references; the parsed entry exactly equals the sole native query result. No exact P1 or engineered-stock sequence comparison was performed. |
| source-7 | source:interpro:IPR052127:json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR052127/ | context_only | Read complete native JSON, including family type, PANTHER member, hierarchy, description, literature and AI-review flags. Use classification identity only; the descriptive paragraph is explicitly AI-generated and unchecked and does not supply causal scientific evidence. |
| source-8 | source:negauto:NCBITaxon452589; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Read complete native taxonomy XML, including strain/species lineage, names, ranks, genetic codes and dates. The response identifies the reference strain, not P1/ATCC74058 or exact experimental constructs. Native request: db=taxonomy, id=452589, retmode=xml; the exact original URL is retained in acquisition provenance. |
| source-9 | doi:10.1093/jxb/19.1.125; https://oup.silverchair-cdn.com/article-minimal/447341 | supports | Re-read the complete cached original publisher abstract and identity. Reverified original, library object, record and current receipt; no new full-paper access, native figures or experimental-stock provenance. |

## Limits And Additional Notes

- The graph represents separate qualified Ste12 and Tmk1 contributions in Trichoderma atroviride P1/ATCC 74058, not a universal mechanism for negative autotropism or all Ste12-family proteins.
- Ste12 deletion and homologous C2 complementation support a genetic contribution. One stable homologous deletion clone was recovered from twenty transformants; those transformants are not independent phenotype replicates. Figure4 provides qualitative microscopy, without a trajectory-level effect size or independently specified biological-replicate count.
- Ste12 rich-medium extension is reported as similar to parental growth, but branching, colony development, fusion/network connectivity and nutrient transport remain possible mediators. Tmk1 has broader extension and development defects. Neither contribution isolates selective neighbor sensing.
- Ste12 complementation is not a Tmk1 rescue. The Tmk1 deletion strain is attributed to earlier construction work that was not newly inspected; FigureS1 does not validate its knockout genotype. Shared phenotypes and Figure9 are a model, not direct phosphorylation, epistasis or a resolved Tmk1-to-Ste12 order.
- Original Figures1,2,4,9 and every panel of FigureS1 were visually inspected. Selected Methods, characterization, mutant-generation, avoidance and carbon-utilization Results and the complete Discussion were read; the entire article was not comprehensively inspected. Preserve 5141-kb prose versus 5141-bp genotype labels and differing GABA Results/Discussion statements. No GABA mechanism is selected.
- Current G9P4E0 is an unreviewed 672-residue TRIATDRAFT_29631 reference, entry58/sequence1, taxon452589 and proteomeUP000005426. The full query result equals the exact entry. The primary Figure1 names IMI206040, distinct from P1/ATCC74058 assays. No exact P1/reference sequence equality or automatic phenotype transfer is asserted; preliminary WGS and inferred-homology cautions remain.
- IPR052127 supplies a checked whole-family classification distinct from the STE_N domain. Its description is explicitly AI-generated and unchecked and is not causal support. Automatic PMK1/MSB2 and yeast-complex annotations on the sequence entry are not imported as the mechanism. Tmk1 retains a reviewed whole-protein label without an exact accession.
- Native taxonomy confirms that reference strain452589 belongs to species63577. The organism example remains species-level and explicitly concerns the P1 assay; IMI206040/ATCC20476 is not asserted to be the same stock. Engineered deletion/rescue controls are not natural phenotype-negative isolates.
- The 2025 study retrospectively analyzes earlier microfluidic work; it is not independent replication of those datasets. Current inspection covers native text and Table2 text. Prior Figure5/Table2 pixel checks remain historical, and movies and original earlier datasets were not analyzed. Lateral avoidance, head-on arrest/cytoplasm retreat and directional memory remain distinct. The ro-1 comparison does not establish a sequence-verified dynein mechanism.
- The reused 1968 original publisher abstract supports emergence orientation and substrate dependence only. Full-paper access, figures, stocks and sample sizes remain unresolved. Proposed inhibitory cues or oxygen depletion do not establish a universal receptor pathway.
- Seven excerpts were independently matched against retained originals. The live abstract tool is a separate bounded adjunct; its exact statuses are recorded without treating inconclusive results as original-source verification. Bounded notice searches are not exhaustive correction/retraction clearance. No paid provider, independent agent review, human sign-off or raw-data reanalysis was performed.
- Actual publication receipts distinguish shared objects from durable pending imports, including one reused abstract registration. Empty catalog results or generic get failures do not prove remote absence. Preflight failures and corrected request-parameter representations are preserved privately without changing original acquisition provenance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T060412Z-negative-autotropism-ste12-tmk1-contributions
kind: record
repository: culturebotai/TraitMech
title: 'Negative autotropism: separate Ste12 and Tmk1 contributions'
started_at: '2026-12-15T04:54:15Z'
finished_at: '2026-12-15T06:04:12Z'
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
summary: Assess separate Ste12 and Tmk1 contributions to hyphal avoidance, with qualitative
  sampling, growth/network confounds and reference-strain boundaries.
source:
  git_revision: 2f0d09bb8f46bd0ac7e5cec5452fabe47e01dac9
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: da8896328a0fd6cc92f1adf0d8be8980d0ddd41f3172c7936f2c7f119b293ac1
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 2252f38f249f04ffc10c761e5ec43e8dba0611cb9645000917628d5b6c0f2786
    role: context
  - path: app/dashboard/priority.json
    sha256: 42b6d0890ab6914dc52c9c5f6385db4d30f043d46e587e84a7db1d833a3654ad
    role: context
  - path: app/discussions/data.js
    sha256: 49f2832f4a4c38088f65291c5cfec64118b2e2c7a9671aa8e20dee7eee494c22
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/negative_autotropism.yaml
    sha256: 9dff0b3df22b542099448b0fdb2678c4e7a9f63239b308bf40f396ba3fea1240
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
  - path: history/records/negative_autotropism/2026-12-15T054442Z-codex-37eb58.yaml
    sha256: 76cba780e90f7bf9d01dfd5d580eebe417cd7a175e3c2fddd0a6c9e9c33bce9b
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: ab5d8beea61df9f0b53d6871dd016af9cd47161a42478b01da1240d3e11fd67b
    role: context
  - path: pages/category/physiology.html
    sha256: 18d7ce49d86477b29227829e76c4f962382cb504cbe2830257ae6d7af3d39a11
    role: context
  - path: pages/data/traits.json
    sha256: 79569c0487ac27439e5e8d7a670999bed870b86a65a263eb9e5defc434715934
    role: context
  - path: pages/traits/physiology/negative_autotropism.html
    sha256: b1d79bdb575123d485582601a3709786eddf77b21e85f39a32e6a40f0e796980
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: ee0fb5e3cc744aa55a737697099721da63bbb376ca5f2ebe6d4c332424879649
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: c9cb578b8c4c199bb985d81dfa14d0e6c41448ac25f8f31a1e3c49b17cb1c6f4
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 3eb7a2c7ec71afe0b35737c7cb0d3beb2c83045f13361ab90fe6f8b81efd3ebd
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 775312d7bf10594762b84d215e914aa6888829635eeeaec66079a9035f04cb2e
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: c05866022dd95a42a6333e763d646ae525735a0aac028b576be5a95d0ddd92e0
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c45d1ca565e0295c01a9490ff02ccf6c36ecde350abe54b412ff541dcbd32bce
    role: context
  - path: research/negative_autotropism-causal-research-2026-12-15.md
    sha256: e424f380fa5bb1f43901da94a82ceee6a31ff67fddbed8242ef1b5c3078c8d12
    role: context
  - path: research/negative_autotropism-causal-sources-2026-12-15.json
    sha256: 32cd1aa02eac15ca9953081433efdca7f2804aa174eecb6445dfeb7c7e0263ea
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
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
- target_id: traitmech:000603
  path: data/traits/physiology/negative_autotropism.yaml
  label: negative autotropism
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, four nodes and three edges, one qualified protein reference
    and organism example, three root evidence items, discussions, histories and affected
    products.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000603
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source material
    reason: 1968 full paper; current-round 2025 Figure5/Table2 pixels and movies;
      earlier microfluidic datasets; prior Tmk1 construction source; remaining 2014
      figures, raw data and comprehensive article coverage.
  - target: Mechanistic extrapolation
    reason: No direct Tmk1-to-Ste12 order, ligand/receptor, selective sensing, DNA-target
      occupancy, exact P1/reference sequence equality, AI-description mechanism or
      universal family phenotype.
  - target: Comprehensive surveillance
    reason: Bounded notice searches and retained CBORG failures are not exhaustive
      literature or correction/retraction clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000603
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000603
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000603
  command: uv run --offline python .temp/causal-20261210/inspect_negauto_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000603
  command: uv run --offline python .temp/causal-20261210/verify_negauto_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Nine native objects, actual library receipts and seven literal excerpts
    verified with representation limits.
  target_ids:
  - traitmech:000603
  command: uv run --offline python .temp/causal-20261210/verify_negauto_sources.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000603
  command: uv run --offline python .temp/causal-20261210/check_negauto_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One qualified unreviewed Ste12 reference passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000603
  command: uv run --offline python .temp/causal-20261210/run_negauto_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: Bounded live abstract comparison
  status: passed
  required: true
  summary: 'The tool completed with exit0: two VERIFIED, four NOT_IN_ABSTRACT and
    one UNRESOLVED excerpt. The inconclusive checks are preserved; retained originals
    independently verify all seven excerpts.'
  target_ids:
  - traitmech:000603
  command: just verify-snippets --record .temp/causal-20261210/negauto-record-draft.yaml
    --out .temp/causal-20261210/negauto-live-snippets.tsv
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.3390/biomimetics10050287
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12109565/fullTextXML
  accessed_at: '2026-12-15T05:31:13.348887Z'
  support: supports
  summary: Read native identity, license, abstract, complete Methods, section3.2 retrospective
    selection, section3.4.1 negative autotropism, native Table2 text, Conclusions
    and relevant reference identities. Figure5/Table2 pixels remain the earlier record
    inspection; current movies, raw data, original prior datasets and supplementary
    methods were not inspected.
  snapshot_sha256: a767c1cd156a908523924e75e5d2a619492f92d3bb9a90adff392866698f4c49
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1371/journal.pone.0111636
  locator: https://journals.plos.org/plosone/article/file
  accessed_at: '2026-12-15T05:31:13.352311Z'
  support: supports
  summary: Read native identity, license and abstract; complete Cultivation, Molecular
    techniques/mutant generation and Microscopic analyses Methods; Ste12 characteristics,
    mutant generation and negative-autotropism Results; entire Discussion and original
    FigureS1 caption. Main Figures1/2/4/9 captions and Table1 were read in those sections.
    Original figure pixels remain pending; other Results/Methods and raw data were
    not comprehensively reanalyzed.
  snapshot_sha256: 81387ecf0b37ce7c93af7bb1809acfb132257fe9c222bc4ce0252341016c6bc3
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1371/journal.pone.0111636
  locator: https://journals.plos.org/plosone/article/file
  accessed_at: '2026-12-15T05:31:13.415256Z'
  support: supports
  summary: Validated 16-page native PDF identity against JATS and visually read original
    Figures1,2,4,9 with captions and adjacent text on pages4,5,9,14. Other main figure
    pixels were not inspected; no raw microscopy, trajectory or statistical reanalysis.
  snapshot_sha256: cbc6f77761d46ca59230488bd1f6e106ffdded9a0c408cbaf87818b11e7639ad
- evidence_id: source-4
  kind: primary_source
  reference: source:plos:10.1371/journal.pone.0111636:genotype-s1-tiff
  locator: https://journals.plos.org/plosone/article/file
  accessed_at: '2026-12-15T05:31:13.421689Z'
  support: supports
  summary: Visually inspected all four panels of the original TIFF and read the complete
    native JATS caption. Rendering used MuPDF without inferential image enhancement;
    no raw-band quantification or independent sequencing.
  snapshot_sha256: 529231adec439149216a7aea33c7bb303eb52774272a7bcf3da4fbeac670bcbb
- evidence_id: source-5
  kind: database
  reference: source:uniprot:negauto:ste12-reference-query
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-15T05:31:13.422993Z'
  support: context_only
  summary: Read the sole returned native entry identity, gene, taxon, sequence/version
    and cross-references. This is a bounded discovery response; the exact-entry, family
    and taxonomy endpoints require separate checks. The native query used size=25;
    exact request parameters remain in the original acquisition and assessment.
  snapshot_sha256: 3016389f91a5a0d186fc65657f3d65aaa9981002fe8bdb79d83f75447dcb4f9e
- evidence_id: source-6
  kind: database
  reference: source:uniprot:G9P4E0:json
  locator: https://rest.uniprot.org/uniprotkb/G9P4E0.json
  accessed_at: '2026-12-15T05:31:13.424412Z'
  support: context_only
  summary: Read the complete exact-entry JSON, including comments, preliminary-WGS
    caution, features, reference provenance, amino-acid sequence and cross-references;
    the parsed entry exactly equals the sole native query result. No exact P1 or engineered-stock
    sequence comparison was performed.
  snapshot_sha256: 53d0929f3fdeecc16368059107a31fa3fc6b1cc63b16e933af01886f01d7c0cd
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR052127:json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR052127/
  accessed_at: '2026-12-15T05:31:13.425811Z'
  support: context_only
  summary: Read complete native JSON, including family type, PANTHER member, hierarchy,
    description, literature and AI-review flags. Use classification identity only;
    the descriptive paragraph is explicitly AI-generated and unchecked and does not
    supply causal scientific evidence.
  snapshot_sha256: 07981ab10608a3a39bc0e2c202e0a2107b07a57b5592407195f412d96cd9fb30
- evidence_id: source-8
  kind: database
  reference: source:negauto:NCBITaxon452589
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-15T05:31:13.427133Z'
  support: context_only
  summary: 'Read complete native taxonomy XML, including strain/species lineage, names,
    ranks, genetic codes and dates. The response identifies the reference strain,
    not P1/ATCC74058 or exact experimental constructs. Native request: db=taxonomy,
    id=452589, retmode=xml; the exact original URL is retained in acquisition provenance.'
  snapshot_sha256: 7a70eca78e40e8c1781ca1cffb8089d5a0e655588ea35147a9e05c04119c8214
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1093/jxb/19.1.125
  locator: https://oup.silverchair-cdn.com/article-minimal/447341
  accessed_at: '2026-12-15T05:31:13.428681Z'
  support: supports
  summary: Re-read the complete cached original publisher abstract and identity. Reverified
    original, library object, record and current receipt; no new full-paper access,
    native figures or experimental-stock provenance.
  snapshot_sha256: a670eb38e856c08d66f5d786f825a1a7ef6190fb788a0f0c70af1537f0d3226c
assessments:
- assessment_id: identity
  area: identity
  topic: Directional avoidance is separate from arrest and retreat
  outcome: supported
  summary: The unchanged definition concerns same-species-directed growth away. The
    2025 retrospective study distinguishes lateral diversion, head-on arrest/retreat
    and possible directional memory. Table2 qualitative categories are not replication
    counts. The 1968 original abstract concerns germ-tube emergence, substrate dependence
    and distinct germination timing. Neither paper establishes a universal inhibitory
    cue or oxygen mechanism. Current text checks and historical image checks are distinguished.
  target_ids:
  - traitmech:000603
  evidence_ids:
  - source-1
  - source-9
- assessment_id: ste12-contribution
  area: graph
  topic: Deletion and homologous rescue support edge0
  outcome: supported
  summary: Native avoidance Results and original Figure4A compare parental P1, the
    selected ste12 deletion and homologously complemented C2. FigureS1 supports the
    reported deletion/complementation genotype and transcript controls. One stable
    homologous null from twenty transformants is not twenty independent phenotype
    replicates. Rich-medium extension is reported as similar, but branching, development,
    fusion/network and nutrient-transport alternatives remain. The edge is a qualified
    genetic contribution.
  target_ids:
  - traitmech:000603
  evidence_ids:
  - source-2
  - source-3
  - source-4
- assessment_id: tmk1-contribution
  area: graph
  topic: A separate deletion comparison supports edge1 with stronger confounding
  outcome: supported
  summary: The reported tmk1 deletion also loses avoidance and forms aggregates in
    Figure4A. Its broader growth defects remain explicit. The Ste12 rescue and FigureS1
    controls are not Tmk1 rescue or genotype confirmation. The prior construction
    source was not newly inspected. Shared phenotypes and Figure9 do not establish
    direct phosphorylation, epistasis or a causal Tmk1-to-Ste12 order.
  target_ids:
  - traitmech:000603
  evidence_ids:
  - source-2
  - source-3
  - source-4
- assessment_id: phenotype-realization
  area: graph
  topic: Growth away from neighbors realizes edge2
  outcome: supported
  summary: Original Figure4A and its native Results describe peripheral hyphae growing
    away from neighbors. This realizes the record definition by curator interpretation
    and is not another molecular perturbation. Qualitative microscopy supplies no
    trajectory-level effect size or independently specified biological-replicate count.
    Nylon-fiber attachment in Figure4B, host coiling, fusion, branching alone and
    faster growth are separate readouts.
  target_ids:
  - traitmech:000603
  evidence_ids:
  - source-2
  - source-3
- assessment_id: reference-identity
  area: grounding
  topic: IMI206040 sequence reference remains distinct from P1 assays
  outcome: supported
  summary: Current G9P4E0 is an unreviewed 672-residue TRIATDRAFT_29631 reference,
    entry58/sequence1, taxon452589 and proteomeUP000005426. The full native query
    result equals the exact current entry. Original Figure1 explicitly labels IMI206040.
    The study experiments use P1/ATCC74058; neither exact allele equality nor phenotype
    transfer to IMI206040/ATCC20476 is asserted. Preliminary-WGS and inferred-homology
    cautions remain.
  target_ids:
  - traitmech:000603
  evidence_ids:
  - source-6
  - source-5
  - source-8
  - source-2
  - source-3
- assessment_id: family-example
  area: grounding
  topic: Family identity and species example have bounded roles
  outcome: supported
  summary: IPR052127 supplies whole-family identity distinct from STE_N domains. Its
    description is AI-generated and unchecked and supplies no causal support. Automatic
    PMK1/MSB2 and yeast-complex annotations do not establish the represented mechanism.
    Tmk1 retains a reviewed whole-protein label without an exact accession. Native
    taxonomy confirms species63577 above reference strain452589; the canonical example
    concerns parental P1 assays at species level.
  target_ids:
  - traitmech:000603
  evidence_ids:
  - source-7
  - source-6
  - source-8
  - source-2
- assessment_id: source-boundaries
  area: evidence
  topic: Native image controls, discrepancies and legacy limits remain explicit
  outcome: supported
  summary: Original Figures1,2,4,9 and all four FigureS1 panels were inspected. Selected
    Methods and Results and complete Discussion were read without claiming comprehensive
    article coverage. Preserve 5141-kb prose versus5141-bp genotype labels and differing
    GABA Results/Discussion statements; no GABA edge is selected. The 2025 ro-1 comparison
    is not a sequence-verified dynein mechanism, and its original prior datasets and
    current movies remain uninspected. The 1968 source remains abstract-only.
  target_ids:
  - traitmech:000603
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-1
  - source-9
- assessment_id: provenance
  area: provenance
  topic: Guarded curation and actual publication states
  outcome: supported
  summary: 'Nine native objects represent three primary publications and reference
    databases, including one reused original abstract registration. Seven literal
    excerpts, source hashes and actual receipts were checked; receipt states are {''pending'':
    9}. Pending imports are not shared and get failures do not establish remote absence.
    Guarded mutation, append-only history, maintained regeneration, live protein validation
    and full QC at the exact source commit passed. This is author self-review.'
  target_ids:
  - traitmech:000603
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
findings: []
actions: []
links:
- research/negative_autotropism-causal-sources-2026-12-15.json
- research/negative_autotropism-causal-research-2026-12-15.md
- history/records/negative_autotropism/2026-12-15T054442Z-codex-37eb58.yaml
limitations:
- The graph represents separate qualified Ste12 and Tmk1 contributions in Trichoderma
  atroviride P1/ATCC 74058, not a universal mechanism for negative autotropism or
  all Ste12-family proteins.
- Ste12 deletion and homologous C2 complementation support a genetic contribution.
  One stable homologous deletion clone was recovered from twenty transformants; those
  transformants are not independent phenotype replicates. Figure4 provides qualitative
  microscopy, without a trajectory-level effect size or independently specified biological-replicate
  count.
- Ste12 rich-medium extension is reported as similar to parental growth, but branching,
  colony development, fusion/network connectivity and nutrient transport remain possible
  mediators. Tmk1 has broader extension and development defects. Neither contribution
  isolates selective neighbor sensing.
- Ste12 complementation is not a Tmk1 rescue. The Tmk1 deletion strain is attributed
  to earlier construction work that was not newly inspected; FigureS1 does not validate
  its knockout genotype. Shared phenotypes and Figure9 are a model, not direct phosphorylation,
  epistasis or a resolved Tmk1-to-Ste12 order.
- Original Figures1,2,4,9 and every panel of FigureS1 were visually inspected. Selected
  Methods, characterization, mutant-generation, avoidance and carbon-utilization Results
  and the complete Discussion were read; the entire article was not comprehensively
  inspected. Preserve 5141-kb prose versus 5141-bp genotype labels and differing GABA
  Results/Discussion statements. No GABA mechanism is selected.
- Current G9P4E0 is an unreviewed 672-residue TRIATDRAFT_29631 reference, entry58/sequence1,
  taxon452589 and proteomeUP000005426. The full query result equals the exact entry.
  The primary Figure1 names IMI206040, distinct from P1/ATCC74058 assays. No exact
  P1/reference sequence equality or automatic phenotype transfer is asserted; preliminary
  WGS and inferred-homology cautions remain.
- IPR052127 supplies a checked whole-family classification distinct from the STE_N
  domain. Its description is explicitly AI-generated and unchecked and is not causal
  support. Automatic PMK1/MSB2 and yeast-complex annotations on the sequence entry
  are not imported as the mechanism. Tmk1 retains a reviewed whole-protein label without
  an exact accession.
- Native taxonomy confirms that reference strain452589 belongs to species63577. The
  organism example remains species-level and explicitly concerns the P1 assay; IMI206040/ATCC20476
  is not asserted to be the same stock. Engineered deletion/rescue controls are not
  natural phenotype-negative isolates.
- The 2025 study retrospectively analyzes earlier microfluidic work; it is not independent
  replication of those datasets. Current inspection covers native text and Table2
  text. Prior Figure5/Table2 pixel checks remain historical, and movies and original
  earlier datasets were not analyzed. Lateral avoidance, head-on arrest/cytoplasm
  retreat and directional memory remain distinct. The ro-1 comparison does not establish
  a sequence-verified dynein mechanism.
- The reused 1968 original publisher abstract supports emergence orientation and substrate
  dependence only. Full-paper access, figures, stocks and sample sizes remain unresolved.
  Proposed inhibitory cues or oxygen depletion do not establish a universal receptor
  pathway.
- Seven excerpts were independently matched against retained originals. The live abstract
  tool is a separate bounded adjunct; its exact statuses are recorded without treating
  inconclusive results as original-source verification. Bounded notice searches are
  not exhaustive correction/retraction clearance. No paid provider, independent agent
  review, human sign-off or raw-data reanalysis was performed.
- Actual publication receipts distinguish shared objects from durable pending imports,
  including one reused abstract registration. Empty catalog results or generic get
  failures do not prove remote absence. Preflight failures and corrected request-parameter
  representations are preserved privately without changing original acquisition provenance.
tags:
- microbiology
- negative-autotropism
- fungal-growth
- primary-evidence
```
