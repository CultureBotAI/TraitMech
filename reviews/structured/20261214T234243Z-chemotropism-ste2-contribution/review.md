# Chemotropism: stimulus-specific fungal Ste2 contribution

- Review: 20261214T234243Z-chemotropism-ste2-contribution
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T22:59:49Z
- Finished UTC: 2026-12-14T23:42:43Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a conditional receptor contribution to directed fungal growth while distinguishing assay selection, genotype controls, genomic reference identity and natural-isolate provenance.

## Scope And Provenance

Whole record, three nodes, two edges, one qualified genomic protein reference, one new canonical species example, two root evidence items, discussions, both histories and derived products.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6e00f72d76aba9f9950e366509dbb73dbc7c85b9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000597 | data/traits/physiology/chemotropism.yaml | maintained | chemotropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000597 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000597 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000597 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000597 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000597 | Seven selected native objects, actual library receipts and four bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000597 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000597 | One unreviewed PH-1 genomic reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Directional polarized growth retains both response polarities

identity: supported. Targets: traitmech:000597.

The unchanged definition describes growth oriented by a chemical gradient, distinct from locomotion, speed or biomass alone. The representative graph addresses attraction in GZ-3639 without narrowing the class to this strain or to positive responses. Hierarchy and PROPOSED status are preserved.

### Genetic intervention supports edge 0 under tested conditions

graph: supported. Targets: traitmech:000597.

Original Figure 4 and supplementary S5 display loss of the tested pheromone, wheat-head-exudate and HRP directional responses in three deletion isolates and restoration after STE2 reintroduction. Methionine attraction remains detectable. Shorter deletion conidia and nonsignificant growth comparisons prevent an equivalence or complete pleiotropy-clearance claim. The source supports a qualified contribution, not universal necessity or direct molecular binding.

### The measured directional response realizes edge 1

graph: supported. Targets: traitmech:000597.

The assay compares germ tubes oriented toward test and control sources after approximately 14 hours at 22 C in 0.5 percent water agar. Single-germ-tube and angle restrictions constrain the sampled population; 500 scored cells per plate are not 500 independent replicates. Directed hyphal growth realizes chemotropism without claiming an additional independent genetic experiment.

### Separate perturbations and phosphorylation do not establish biochemical order

graph: supported. Targets: traitmech:000597.

The HRP-associated Mgv1 signal is quantified relative to tubulin, not automatically as the phosphorylated fraction of total Mgv1. Separate MGV1, BMH1 and BMH2 perturbations do not establish direct interactions or an ordered Ste2 cascade. Wheat-exudate peroxidase candidates and activity manipulations do not identify the signal or show receptor binding. Infection assays do not isolate chemotropism as a mediator. These links are excluded.

### The PH-1 reference bridge is explicit and bounded

grounding: supported. Targets: traitmech:000597.

Native UniProt I1RG07 and RefSeq XP_011318606.1 have identical 386-residue sequences. The transcript XM_011320304.1 names FGSG_02655; original internal primers predict the stated 657-base-pair product. I1RG07 remains unreviewed, entry 62/sequence 1, PH-1 taxon 229533 and proteome UP000070720. The whole Ste2 family IPR000366 grounds the generic node; the regional superfamily and receptor activity are not exact whole-protein identities. No complete GZ-3639 allele or PH-1 phenotype equivalence is claimed.

### Independent isolate provenance qualifies the measured wild-type example

evidence: supported. Targets: traitmech:000597.

Sridhar2020 supplies the GZ-3639 directional-growth phenotype. Rhoades2024 Table 1 separately identifies GZ3639 as a Kansas wheat isolate and PH1 as a Michigan wheat isolate; its other results are not imported. Native taxonomy confirms NCBITaxon5518 at species rank. The canonical example uses the phenotype citation and an explicit strain/assay note, without calling the species ID a strain ID or equating current laboratory stocks.

### Source discrepancies limit reconstruction and quantitative claims

evidence: supported. Targets: traitmech:000597.

S4 and Table S1 disagree on a junction-primer pair; the complement PCR image and main genotype table differ in HPH representation. Methods reverses the MGV1/tubulin primer assignments relative to Table S1. Main figures print inconsistent dimensional units, and supplemental replication descriptions differ from the broad Methods statement. These issues remain explicit. They do not justify reconstructing complete cassettes, precise effect sizes or statistical equivalence.

### Native objects, scoped source checks and exact-commit validation

provenance: supported. Targets: traitmech:000597.

Seven selected native objects include one reused family response. All seven main images, six supplemental figures and primer-table pages were inspected; the separate 2024 source has a narrow provenance-only scope. Four literal evidence occurrences total 23 words, including a shortened six-word existing root excerpt. Actual publication states are {'pending': 7}. Pending is not shared. Guarded curation, both histories, maintained products, a live protein audit and full QC passed at the source commit. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41598-020-67597-z; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7329813/fullTextXML | supports | Read native identity, license, abstract, all 59 body paragraphs, all seven main-figure captions, Table 1 and both supplement filenames. Original main-figure pixels, two supplemental PDFs, complete references and raw experimental data remain uninspected at this canary. |
| source-2 | source:pmc:PMC7329813:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7329813/supplementaryFiles | supports | Viewed all seven original main JPEGs and all six supplementary figures S1-S6 on rendered PDF pages 2-7. Read both complete supplemental PDF text extractions; viewed the two Table S1 pages 2-3. Title pages were text-read. No raw data, laboratory-stock resequencing, complete primer realignment or image-forensics examination is claimed. |
| source-3 | source:uniprot:FGSG_02655-candidates-json; https://rest.uniprot.org/uniprotkb/search | context_only | Read complete native UniProt identity, features, annotation status, references and sequence, and the complete native RefSeq transcript. Compared all 386 translated residues and the two internal STE2 primers transcribed from original Table S1. Used the existing native InterPro family object for semantic identity only. |
| source-4 | source:ncbi:XM_011320304-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Read complete native UniProt identity, features, annotation status, references and sequence, and the complete native RefSeq transcript. Compared all 386 translated residues and the two internal STE2 primers transcribed from original Table S1. Used the existing native InterPro family object for semantic identity only. |
| source-5 | source:interpro:IPR000366-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000366/ | context_only | Re-read cached native InterPro IPR000366 identity, type, member databases, GO links and descriptive scope. Whole Ste2-family identity is distinct from a transmembrane-region superfamily, receptor activity or organism-specific protein. Descriptive ligand wording is not adopted as experimental evidence. |
| source-6 | doi:10.3390/toxins16090408; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11435622/fullTextXML | supports | Read native article identity and CC BY 4.0 license, the two opening strain-identification sentences of Methods 5.1, complete structured Table 1 and the bibliographic entry for reference 37. Only isolate provenance is selected. Other scientific Results, protocols, figure pixels, supplemental data and the cited 1992 paper were not assessed. |
| source-7 | source:ncbi:taxonomy:5518-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Read the complete native NCBI taxonomy XML, including accepted scientific name, species rank, synonyms, parent, lineage, dates and type-material names. This independently checks the species identifier, not an exact GZ3639 strain identifier or chemotropism phenotype. |

## Limits And Additional Notes

- A representative positive-growth response under the stated strain, stimulus and scoring conditions does not establish a universal chemotropism mechanism or explain negative responses.
- The peroxidase-generated signal, direct Ste2 binding, native biochemical pathway order and mediation of virulence remain unresolved.
- Source primer/genotype labels, length and infection units, normalization descriptions and replication descriptions differ. Qualitative perturbation evidence is retained without reconstructing full cassettes, exact effect sizes or equivalence.
- PH-1 is a genomic reference, not the phenotyped GZ-3639 strain; complete experimental allele, laboratory-stock identity and every construct junction were not independently sequenced.
- The 2024 source was inspected only for article identity/license, opening strain statements, Table 1 and reference 37 bibliography. Its other results and the cited 1992 original were not assessed.
- The reused InterPro object supports family identity only; its inconsistent yeast ligand description is not imported.
- Raw experimental data, image forensics, complete primer realignment and comprehensive correction/retraction surveillance were not performed. CBORG budget errors and bounded searches do not establish literature completeness.
- The historical Yamamoto2024 definition source was not reacquired or freshly reassessed. Library publication follows actual receipt state; pending objects are not reported as shared.
- Scientific review is author self-review, without independent human or agent sign-off.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T234243Z-chemotropism-ste2-contribution
kind: record
repository: culturebotai/TraitMech
title: 'Chemotropism: stimulus-specific fungal Ste2 contribution'
started_at: '2026-12-14T22:59:49Z'
finished_at: '2026-12-14T23:42:43Z'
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
summary: Assess a conditional receptor contribution to directed fungal growth while
  distinguishing assay selection, genotype controls, genomic reference identity and
  natural-isolate provenance.
source:
  git_revision: 6e00f72d76aba9f9950e366509dbb73dbc7c85b9
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 925fb241911e56b0c342f43202d3211143a9018ffa044697d575accd55b7f6f4
    role: context
  - path: app/dashboard/priority.json
    sha256: 3f9dcfaf695ef62bb2ed113a77dafc9fb30962af846191ccc33c0899703335b8
    role: context
  - path: app/discussions/data.js
    sha256: e5de27ec6db0b8f9b30bfca6a98415842108225c520224725e4a9900e3b2bfb0
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/chemotropism.yaml
    sha256: d46e47b9ddf101e0270fc5d1262641bb22eec5c89b204a231c5d34740fb7db8a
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
  - path: history/records/chemotropism/2026-12-14T232236Z-codex-57fed7.yaml
    sha256: 693fc579995b20b87f9cf4746a856d7398e6d65a3693ee9bd536fc57e3455c5f
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 9d315a19efd884c49b2da535ef9fca1620174bc864fa6be385a6d49f3fcc2588
    role: context
  - path: pages/category/physiology.html
    sha256: 7478d267f2c22fb42ff765b53a4a035473f375899649f9ae9632d085bf0eb871
    role: context
  - path: pages/data/traits.json
    sha256: e83285fca526b68e6ed3abebdea6cf5369aafd9146cc79d23d6f991269e17d5c
    role: context
  - path: pages/traits/physiology/chemotropism.html
    sha256: 7dc9af3b2ead3094772fbd63b0febd05af019a43e9a5371c7595c17977c3b831
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 0b1a40fe0d3ebc046a4f7d6de52a68ad862df89496e8b3947e109916efe94ae4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 862b4c9f73b6d074ed5476bd8105664de8bcccd3e88103de83748edf53814c84
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 6128929273ad3c0ad924e9d8c3f31c8ba14ce4343d220cd9f75a5a6203c339e4
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b1ec3a4ac08f020734eb22bf062181136ba228f418bbd867173671855bb3e1a1
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 46f2f68ca839c8e594cdb05114ef9245674f7bfefa354edf126e7e15e3729326
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3e26f580240d56a3d49a4859254ca530819e21b19fbeaea321da03c742fbf4b2
    role: context
  - path: research/chemotropism-causal-research-2026-12-14.md
    sha256: 17188103c098fa850203f0355f9fa02acd2c5fb2847faef067d2b0e353ca3cf1
    role: context
  - path: research/chemotropism-causal-sources-2026-12-14.json
    sha256: 6370d21ca7e9042e8fa7e664d548a02fe42a82cae30dd5a958ef474f1d261e8e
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
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000597
  path: data/traits/physiology/chemotropism.yaml
  label: chemotropism
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, three nodes, two edges, one qualified genomic protein
    reference, one new canonical species example, two root evidence items, discussions,
    both histories and derived products.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000597
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source components
    reason: Raw experimental data, image forensics, complete primer realignment, experimental-stock
      resequencing, the 1992 origin paper and the 2024 provenance source beyond its
      specified identity, strain statements, Table 1 and bibliography.
  - target: Mechanistic extrapolation
    reason: No peroxidase-generated ligand, direct Ste2 binding, ordered MAPK chain,
      virulence mediation, negative-response mechanism or universal requirement is
      asserted.
  - target: Historical source and comprehensive surveillance
    reason: Yamamoto2024 remains historical. Bounded notice searches and CBORG budget
      failures do not establish exhaustive literature or correction/retraction clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000597
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000597
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000597
  command: uv run --offline python .temp/causal-20261210/inspect_chemotropism_final.py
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
  - traitmech:000597
  command: uv run --offline python .temp/causal-20261210/verify_chemotropism_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Seven selected native objects, actual library receipts and four bounded
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000597
  command: uv run --offline python .temp/causal-20261210/verify_chemotropism_sources.py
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
  - traitmech:000597
  command: uv run --offline python .temp/causal-20261210/check_chemotropism_candidate_v3.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One unreviewed PH-1 genomic reference passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000597
  command: uv run --offline python .temp/causal-20261210/run_chemotropism_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s41598-020-67597-z
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7329813/fullTextXML
  accessed_at: '2026-12-14T23:16:45.929431Z'
  support: supports
  summary: Read native identity, license, abstract, all 59 body paragraphs, all seven
    main-figure captions, Table 1 and both supplement filenames. Original main-figure
    pixels, two supplemental PDFs, complete references and raw experimental data remain
    uninspected at this canary.
  snapshot_sha256: f96feeb4c55532a507402d3335ff57e32cf5839ec3d33adde9283e25929b05a6
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:PMC7329813:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7329813/supplementaryFiles
  accessed_at: '2026-12-14T23:16:45.947577Z'
  support: supports
  summary: Viewed all seven original main JPEGs and all six supplementary figures
    S1-S6 on rendered PDF pages 2-7. Read both complete supplemental PDF text extractions;
    viewed the two Table S1 pages 2-3. Title pages were text-read. No raw data, laboratory-stock
    resequencing, complete primer realignment or image-forensics examination is claimed.
  snapshot_sha256: 7f6ab8895d11a96c12ced4af498d4fc3be14885139f4050be5acc7997c0b500f
- evidence_id: source-3
  kind: database
  reference: source:uniprot:FGSG_02655-candidates-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-14T23:16:45.948501Z'
  support: context_only
  summary: Read complete native UniProt identity, features, annotation status, references
    and sequence, and the complete native RefSeq transcript. Compared all 386 translated
    residues and the two internal STE2 primers transcribed from original Table S1.
    Used the existing native InterPro family object for semantic identity only.
  snapshot_sha256: fdfc0096e4ea4f42d02d638a1170c32d8b43c4f80cd6e0a7f8d34b1cf669c094
- evidence_id: source-4
  kind: database
  reference: source:ncbi:XM_011320304-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-14T23:16:45.949341Z'
  support: context_only
  summary: Read complete native UniProt identity, features, annotation status, references
    and sequence, and the complete native RefSeq transcript. Compared all 386 translated
    residues and the two internal STE2 primers transcribed from original Table S1.
    Used the existing native InterPro family object for semantic identity only.
  snapshot_sha256: db018fd8f5b1c35514e06ed3dc603d25c195f24eebcad45ed70d97d027c3daec
- evidence_id: source-5
  kind: database
  reference: source:interpro:IPR000366-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000366/
  accessed_at: '2026-12-14T23:16:45.950195Z'
  support: context_only
  summary: Re-read cached native InterPro IPR000366 identity, type, member databases,
    GO links and descriptive scope. Whole Ste2-family identity is distinct from a
    transmembrane-region superfamily, receptor activity or organism-specific protein.
    Descriptive ligand wording is not adopted as experimental evidence.
  snapshot_sha256: ed59026f974667e14b7151ff2bb047527f91b4716077f408891cbdf946e619a7
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.3390/toxins16090408
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11435622/fullTextXML
  accessed_at: '2026-12-14T23:16:45.951558Z'
  support: supports
  summary: Read native article identity and CC BY 4.0 license, the two opening strain-identification
    sentences of Methods 5.1, complete structured Table 1 and the bibliographic entry
    for reference 37. Only isolate provenance is selected. Other scientific Results,
    protocols, figure pixels, supplemental data and the cited 1992 paper were not
    assessed.
  snapshot_sha256: 642f8a484d0b17e900a3dc207f867aee6ca75de92dd10919ba0c900aaddfbfb7
- evidence_id: source-7
  kind: database
  reference: source:ncbi:taxonomy:5518-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-14T23:16:45.952376Z'
  support: context_only
  summary: Read the complete native NCBI taxonomy XML, including accepted scientific
    name, species rank, synonyms, parent, lineage, dates and type-material names.
    This independently checks the species identifier, not an exact GZ3639 strain identifier
    or chemotropism phenotype.
  snapshot_sha256: 12225c218a06a9f46ffa02b9425cbd8bbbda519598db1244bc288749f098416d
assessments:
- assessment_id: identity
  area: identity
  topic: Directional polarized growth retains both response polarities
  outcome: supported
  summary: The unchanged definition describes growth oriented by a chemical gradient,
    distinct from locomotion, speed or biomass alone. The representative graph addresses
    attraction in GZ-3639 without narrowing the class to this strain or to positive
    responses. Hierarchy and PROPOSED status are preserved.
  target_ids:
  - traitmech:000597
  evidence_ids:
  - source-1
- assessment_id: receptor-contribution
  area: graph
  topic: Genetic intervention supports edge 0 under tested conditions
  outcome: supported
  summary: Original Figure 4 and supplementary S5 display loss of the tested pheromone,
    wheat-head-exudate and HRP directional responses in three deletion isolates and
    restoration after STE2 reintroduction. Methionine attraction remains detectable.
    Shorter deletion conidia and nonsignificant growth comparisons prevent an equivalence
    or complete pleiotropy-clearance claim. The source supports a qualified contribution,
    not universal necessity or direct molecular binding.
  target_ids:
  - traitmech:000597
  evidence_ids:
  - source-1
  - source-2
- assessment_id: phenotype-realization
  area: graph
  topic: The measured directional response realizes edge 1
  outcome: supported
  summary: The assay compares germ tubes oriented toward test and control sources
    after approximately 14 hours at 22 C in 0.5 percent water agar. Single-germ-tube
    and angle restrictions constrain the sampled population; 500 scored cells per
    plate are not 500 independent replicates. Directed hyphal growth realizes chemotropism
    without claiming an additional independent genetic experiment.
  target_ids:
  - traitmech:000597
  evidence_ids:
  - source-1
  - source-2
- assessment_id: pathway-boundaries
  area: graph
  topic: Separate perturbations and phosphorylation do not establish biochemical order
  outcome: supported
  summary: The HRP-associated Mgv1 signal is quantified relative to tubulin, not automatically
    as the phosphorylated fraction of total Mgv1. Separate MGV1, BMH1 and BMH2 perturbations
    do not establish direct interactions or an ordered Ste2 cascade. Wheat-exudate
    peroxidase candidates and activity manipulations do not identify the signal or
    show receptor binding. Infection assays do not isolate chemotropism as a mediator.
    These links are excluded.
  target_ids:
  - traitmech:000597
  evidence_ids:
  - source-1
  - source-2
- assessment_id: protein-reference
  area: grounding
  topic: The PH-1 reference bridge is explicit and bounded
  outcome: supported
  summary: Native UniProt I1RG07 and RefSeq XP_011318606.1 have identical 386-residue
    sequences. The transcript XM_011320304.1 names FGSG_02655; original internal primers
    predict the stated 657-base-pair product. I1RG07 remains unreviewed, entry 62/sequence
    1, PH-1 taxon 229533 and proteome UP000070720. The whole Ste2 family IPR000366
    grounds the generic node; the regional superfamily and receptor activity are not
    exact whole-protein identities. No complete GZ-3639 allele or PH-1 phenotype equivalence
    is claimed.
  target_ids:
  - traitmech:000597
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-5
- assessment_id: canonical-example
  area: evidence
  topic: Independent isolate provenance qualifies the measured wild-type example
  outcome: supported
  summary: Sridhar2020 supplies the GZ-3639 directional-growth phenotype. Rhoades2024
    Table 1 separately identifies GZ3639 as a Kansas wheat isolate and PH1 as a Michigan
    wheat isolate; its other results are not imported. Native taxonomy confirms NCBITaxon5518
    at species rank. The canonical example uses the phenotype citation and an explicit
    strain/assay note, without calling the species ID a strain ID or equating current
    laboratory stocks.
  target_ids:
  - traitmech:000597
  evidence_ids:
  - source-1
  - source-2
  - source-6
  - source-7
- assessment_id: reporting-discrepancies
  area: evidence
  topic: Source discrepancies limit reconstruction and quantitative claims
  outcome: supported
  summary: S4 and Table S1 disagree on a junction-primer pair; the complement PCR
    image and main genotype table differ in HPH representation. Methods reverses the
    MGV1/tubulin primer assignments relative to Table S1. Main figures print inconsistent
    dimensional units, and supplemental replication descriptions differ from the broad
    Methods statement. These issues remain explicit. They do not justify reconstructing
    complete cassettes, precise effect sizes or statistical equivalence.
  target_ids:
  - traitmech:000597
  evidence_ids:
  - source-1
  - source-2
- assessment_id: provenance
  area: provenance
  topic: Native objects, scoped source checks and exact-commit validation
  outcome: supported
  summary: 'Seven selected native objects include one reused family response. All
    seven main images, six supplemental figures and primer-table pages were inspected;
    the separate 2024 source has a narrow provenance-only scope. Four literal evidence
    occurrences total 23 words, including a shortened six-word existing root excerpt.
    Actual publication states are {''pending'': 7}. Pending is not shared. Guarded
    curation, both histories, maintained products, a live protein audit and full QC
    passed at the source commit. This is author self-review.'
  target_ids:
  - traitmech:000597
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
findings: []
actions: []
links:
- research/chemotropism-causal-sources-2026-12-14.json
- research/chemotropism-causal-research-2026-12-14.md
- history/records/chemotropism/2026-12-14T232236Z-codex-57fed7.yaml
limitations:
- A representative positive-growth response under the stated strain, stimulus and
  scoring conditions does not establish a universal chemotropism mechanism or explain
  negative responses.
- The peroxidase-generated signal, direct Ste2 binding, native biochemical pathway
  order and mediation of virulence remain unresolved.
- Source primer/genotype labels, length and infection units, normalization descriptions
  and replication descriptions differ. Qualitative perturbation evidence is retained
  without reconstructing full cassettes, exact effect sizes or equivalence.
- PH-1 is a genomic reference, not the phenotyped GZ-3639 strain; complete experimental
  allele, laboratory-stock identity and every construct junction were not independently
  sequenced.
- The 2024 source was inspected only for article identity/license, opening strain
  statements, Table 1 and reference 37 bibliography. Its other results and the cited
  1992 original were not assessed.
- The reused InterPro object supports family identity only; its inconsistent yeast
  ligand description is not imported.
- Raw experimental data, image forensics, complete primer realignment and comprehensive
  correction/retraction surveillance were not performed. CBORG budget errors and bounded
  searches do not establish literature completeness.
- The historical Yamamoto2024 definition source was not reacquired or freshly reassessed.
  Library publication follows actual receipt state; pending objects are not reported
  as shared.
- Scientific review is author self-review, without independent human or agent sign-off.
tags:
- microbiology
- fungal-chemotropism
- ste2
- primary-evidence
```
