# HetR binding, synthetic PatS inhibition and heterocyst development

- Review: 20261210T192617Z-heterocyst-causal-provenance
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T18:48:45Z
- Finished UTC: 2026-12-10T19:26:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A bounded PCC7120 mechanism separates direct HetR DNA/peptide binding, synthetic PatS perturbation and genetic differentiation, while rejecting historical essential-disulfide/protease interpretations.

## Scope And Provenance

All seven nodes and eight edges of heterocyst_microoxic_nitrogen_fixation, the exact HetR protein reference and the new maturation/signal scope discussion.

Selection: The previous graph combined broad microoxia, envelope and nitrogen-fixation claims without sufficiently separated experimental paths.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dd2056044ec1c5a3c0d9aa2dc54600b994dfb928.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000073 | data/traits/morphology/heterocyst.yaml | maintained | heterocyst |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| audit-graphs | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| audit-graph-protein-taxa | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| audit-predicate-domains | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| audit-snippets | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| audit-uniprot | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| ground-nodes | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| ground-predicates | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| audit-proposals | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| check-biolink-coverage | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| gen-pages | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| gen-priority-dashboard | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| gen-discussions-data | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| validate-history | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| validate-products | passed | True | traitmech:000073 | Maintained command passed; corpus diagnostics are not scientific coverage. |
| Full repository QC | passed | True | traitmech:000073 | Full QC passed on a67a33e2beca3bd55e45309486a165ab337c953a. The review revision adds only the two heterocyst research/provenance documents; the curated trait, implementation and regenerated products are unchanged between these commits. |
| Committed input and post-QC change verification | passed | True | traitmech:000073 | All seventeen inspected inputs match committed blobs. Git comparison permits only the newly added source note and manifest since full QC; separate uncommitted hormogonium work is outside this historical snapshot. |
| Exact excerpts and isolated graph checks | passed | True | traitmech:000073 | Eleven new excerpts match inspected originals. Graph, predicate, protein and grounding checks passed. The sole snippet warning belongs to unchanged evidence[1]; no new warning was suppressed. |
| Maintained writer audit | passed | True | traitmech:000073 | Maintained heuristic audit completed; its legacy corpus diagnostics are not a blanket assertion that every writer satisfies policy. |

## Scientific And Domain Assessments

### HetR molecular activities and synthetic PatS6 inhibition

graph: supported. Targets: traitmech:000073.

Edges0–3 connect hetr_regulator, hetr_dna_binding, hetr_pats6_binding and synthetic_pats6. Hu2015 supplies the full-length protein–DNA complex, sequence-sensitive EMSA, solution peptide binding and an isolated hood–PatS6 complex. E253A and D270A/D278A retain DNA binding but lose peptide sensitivity. PatS6 is a nonconsumed ligand, not an identified natural mature signal. Full-length and isolated-hood affinities differ. The simulation/fluorescence allosteric trajectory remains a model; no full-length ternary structure is claimed.

### Genetic contribution and the visible morphology

graph: supported. Targets: traitmech:000073.

Edges4–5 connect HetR to development and development to the heterocyst trait. Orozco clean deletion and Risser complementation/replacements support a causal contribution in PCC7120. Genetic epistasis does not identify every direct molecular contact. The process-to-trait edge interprets visible differentiation and does not establish oxygen concentration, envelope permeability or nitrogenase flux. A uniquely isolated DNA-binding-to-differentiation step is not asserted because turnover and other functions remain confounded.

### Synthetic pentapeptide perturbation and contradictory early models

graph: supported. Targets: traitmech:000073.

Edges6–7 use the broader chemical affects relation with explicit inhibitory direction. Huang2004 synthetic PatS5 culture perturbation and EMSA support the tested inhibition, with an amino-acid-mixture control retaining binding. The culture dose is not transferred to PatS6 or treated as a physiological concentration. Risser clean chromosomal C48A/S152A replacements retain differentiation, and C48A retains DNA binding. These observations contradict early essential disulfide/protease interpretations, which are excluded from the graph. Kim Fischerella structure is comparative context and not the PCC7120 protein.

### Family, native protein, constructs and molecular functions

grounding: supported. Targets: traitmech:000073.

P27709 is reviewed entry122/sequence3, taxon103690, proteomeUP000002483, 299 residues, hetR/alr2339. Native same-citation links identify Hu PDB4YRV/4YNL. PCC7120 source, E.coli expression host, tagged full protein and isolated hood219–299 are distinct. IPR005319 is a family but its historical protease/disulfide description is not adopted as functional evidence. GO0003677 DNA binding, GO0042277 peptide binding and GO0043158 development were verified as active appropriate aspects; GO0005515 was inspected but not selected. The reference is not experimental-stock sequencing.

### Unresolved natural signals and broader maturation

scope: supported. Targets: traitmech:000073.

The added discussion keeps PatS processing/transport and mature-signal identity, HetN maintenance, nitrogen sensing, transcriptional separation of function, envelope/oxygen protection and nitrogen-fixation branches open for separate primary research. Five main papers and seven selected figures were inspected; Kim supplementary methods, other supplements and raw data were not independently analyzed. Provider research remains discovery provenance. This representative graph does not certify every heterocyst pathway or the corpus.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/srep16470; https://pmc.ncbi.nlm.nih.gov/articles/PMC4649674/ | supports | All main scientific text, Methods, Table1 and captions read; direct DNA complex and synthetic PatS6 binding/inhibition. The full protein–peptide complex was not crystallized; molecular dynamics and fluorescence support a proposed allosteric model, not an observed trajectory. Supplements/raw data not independently inspected.; Original PMC article HTML; timestamp basis: HTTP retrieval completion |
| source-2 | doi:10.1073/pnas.0400429101; https://pmc.ncbi.nlm.nih.gov/articles/PMC387337/ | supports | All main scientific text, Methods and captions read. Synthetic PatS5 culture perturbation and EMSA support the selected edges. Earlier essential C48 disulfide interpretation is challenged by later clean replacements and is not adopted.; Original PMC article HTML; timestamp basis: HTTP retrieval completion |
| source-3 | doi:10.1128/jb.188.5.1808-1816.2006; https://pmc.ncbi.nlm.nih.gov/articles/PMC1426565/ | supports | All main scientific text, Methods, strain table and captions read. Clean hetR deletion and genetic epistasis support a bounded differentiation contribution. Some double-mutant/coexpression results are data-not-shown; direct contacts and processed signal identity are not inferred.; Original PMC article HTML; timestamp basis: HTTP retrieval completion |
| source-4 | doi:10.1128/jb.01241-06; https://pmc.ncbi.nlm.nih.gov/articles/PMC1899400/ | supports | All main scientific text, Methods, mutant table and captions read. Clean chromosomal C48A/S152A replacements and DNA-binding assays refute essentiality in this background. Turnover confounds preclude a uniquely isolated DNA-binding-to-differentiation path.; Original PMC article HTML; timestamp basis: HTTP retrieval completion |
| source-5 | doi:10.1073/pnas.1106840108; https://pmc.ncbi.nlm.nih.gov/articles/PMC3121805/ | context_only | All main scientific text, Table1 and captions read as comparative structural context. Fischerella MV11 protein complements Anabaena, but it is not the PCC 7120 sequence. DNA/peptide docking and transcription-partner recruitment are models. Supplementary methods and raw data not inspected.; Original PMC article HTML; timestamp basis: HTTP retrieval completion |
| source-6 | source:pmc:hu2015-heterocyst-f2-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/61e8/4649674/5deaf2629cc9/srep16470-f2.jpg | supports | This selected figure visually inspected with its legend and main Methods: Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes, or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.; Original PMC figure JPEG; timestamp basis: HTTP retrieval completion |
| source-7 | source:pmc:hu2015-heterocyst-f3-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/61e8/4649674/34634fb655b4/srep16470-f3.jpg | supports | This selected figure visually inspected with its legend and main Methods: Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes, or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.; Original PMC figure JPEG; timestamp basis: HTTP retrieval completion |
| source-8 | source:pmc:huang2004-heterocyst-fig3-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1be7/387337/01050a78047a/zpq0140444240003.jpg | supports | This selected figure visually inspected with its legend and main Methods: Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes, or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.; Original PMC figure JPEG; timestamp basis: HTTP retrieval completion |
| source-9 | source:pmc:huang2004-heterocyst-fig8-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1be7/387337/971f62df0333/zpq0140444240008.jpg | supports | This selected figure visually inspected with its legend and main Methods: Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes, or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.; Original PMC figure JPEG; timestamp basis: HTTP retrieval completion |
| source-10 | source:pmc:orozco2006-heterocyst-f1-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cfe3/1426565/bb18423db31a/zjb0050655400001.jpg | supports | This selected figure visually inspected with its legend and main Methods: Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes, or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.; Original PMC figure JPEG; timestamp basis: HTTP retrieval completion |
| source-11 | source:pmc:risser2007-heterocyst-f1-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4f53/1899400/ffae1195bd0a/zjb0060766080001.jpg | supports | This selected figure visually inspected with its legend and main Methods: Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes, or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.; Original PMC figure JPEG; timestamp basis: HTTP retrieval completion |
| source-12 | source:pmc:risser2007-heterocyst-f5-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4f53/1899400/c6d26a09edab/zjb0060766080005.jpg | supports | This selected figure visually inspected with its legend and main Methods: Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes, or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.; Original PMC figure JPEG; timestamp basis: HTTP retrieval completion |
| source-13 | source:interpro:IPR005319-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005319/ | context_only | Whole-family identity and member signatures checked. The provider description retains disputed early disulfide/protease claims; these annotations are not adopted as mechanistic evidence.; Original native ontology API JSON; timestamp basis: HTTP retrieval completion |
| source-14 | source:quickgo:GO-0043158-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0043158 | context_only | Identifier, active status, label, definition and aspect inspected for development or molecular-function identity; ontology metadata does not itself establish the experimental causal claim.; Original native ontology API JSON; timestamp basis: HTTP retrieval completion |
| source-15 | source:quickgo:GO-0003677-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0003677 | context_only | Identifier, active status, label, definition and aspect inspected for development or molecular-function identity; ontology metadata does not itself establish the experimental causal claim.; Original native ontology API JSON; timestamp basis: HTTP retrieval completion |
| source-16 | source:quickgo:GO-0005515-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0005515 | context_only | Protein-binding definition inspected as broader comparison; peptide binding GO:0042277 was selected for the synthetic hexapeptide activity.; Original native ontology API JSON; timestamp basis: HTTP retrieval completion |
| source-17 | source:quickgo:GO-0042277-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0042277 | context_only | Identifier, active status, label, definition and aspect inspected for development or molecular-function identity; ontology metadata does not itself establish the experimental causal claim.; Original native ontology API JSON; timestamp basis: HTTP retrieval completion |
| source-18 | source:uniprot:P27709-json; https://rest.uniprot.org/uniprotkb/P27709.json | context_only | P27709 identity, taxonomy, entry122/sequence3, proteome, 299-residue sequence, gene, cross-references and primary citation/structure links inspected. Native reference distinguishes original genome sequencing from mechanism experiments; not independent experimental-stock sequencing.; Original native UniProt API JSON; timestamp basis: HTTP retrieval completion |

## Limits And Additional Notes

- Curator self-review only, limited to this representative mechanism and the changed graph/protein/discussion fields. No whole-corpus completion or human sign-off is implied.
- Native PatS/HetN signal identity, transport, exact allosteric trajectory and downstream maturation branches remain unresolved here. Morphology is not a nitrogen-fixation assay.
- Five main papers and seven selected figure images were inspected. No independent raw-data or supplementary-file analysis; some Orozco genetic observations are data-not-shown.
- Eighteen original files have verified hashes and durable library imports. All eighteen captured publication receipts remain pending; no verified shared copy is claimed.
- Unchanged Herrero record evidence[1] retains a visible missing-snippet warning; unchanged definition, hierarchy and canonical example were preserved, not re-adjudicated.
- Full QC passed on the scientific source/product commit; the final source revision adds only two provenance documents. Separate uncommitted hormogonium curation is not assessed by this historical review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T192617Z-heterocyst-causal-provenance
kind: record
repository: culturebotai/TraitMech
title: HetR binding, synthetic PatS inhibition and heterocyst development
started_at: '2026-12-10T18:48:45Z'
finished_at: '2026-12-10T19:26:17Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author performed this review; no independent or human scientific
    sign-off is implied.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: A bounded PCC7120 mechanism separates direct HetR DNA/peptide binding, synthetic
  PatS perturbation and genetic differentiation, while rejecting historical essential-disulfide/protease
  interpretations.
source:
  git_revision: dd2056044ec1c5a3c0d9aa2dc54600b994dfb928
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: data/raw/biolink-model.yaml
    sha256: 4955709e1cac1d26fd657f7a0c29d6c8390f42e41f9ebfab859c82b102f2bebb
    role: context
  - path: data/traits/morphology/heterocyst.yaml
    sha256: 092ac691dc8345755f1055dcbc3258c7307f62c6d90868b393119dd362955933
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
  - path: history/records/heterocyst/2026-12-10T190526Z-codex-0cbf86.yaml
    sha256: 2dc63726a23937f39b9cb6731bd9a689e4f32f5b7f3df8f13b01c5e0e555b16b
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/traits/morphology/heterocyst.html
    sha256: aa785b43acb3af8743c10aceb520de4760bb151dcb617a27fba7995af4dd2756
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 48a41e81cec954a40e60100d5c398b7eb027929bc3b800b25e057ae835af70b9
    role: context
  - path: research/heterocyst-causal-curation-2026-12-10.md
    sha256: 0d1bb34cd91e51dbcecba6e1a90f19ae4777409b8eca633d746ef83485b97c24
    role: context
  - path: research/heterocyst-causal-sources-2026-12-10.json
    sha256: 32814470ea726adf409602c631fc0b1b143988e3ee6bd22c424b222734f42b9e
    role: context
  - path: research/traits/morphology/heterocyst-deep-research-falcon.md
    sha256: be35462d1cd193bb0768dea2c33290fbfe867dcd50228e55c3b084f683584861
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000073
  path: data/traits/morphology/heterocyst.yaml
  label: heterocyst
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/heterocyst.yaml
    role: authoritative trait record
scope:
  description: All seven nodes and eight edges of heterocyst_microoxic_nitrogen_fixation,
    the exact HetR protein reference and the new maturation/signal scope discussion.
  selection: The previous graph combined broad microoxia, envelope and nitrogen-fixation
    claims without sufficiently separated experimental paths.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000073
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other traits and unchanged heterocyst definition, hierarchy, canonical
      example and record-level evidence
    reason: Outside this graph-focused scientific assessment.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just audit-uniprot --merge-existing --accession P27709
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed; corpus diagnostics are not scientific coverage.
  target_ids:
  - traitmech:000073
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on a67a33e2beca3bd55e45309486a165ab337c953a. The review
    revision adds only the two heterocyst research/provenance documents; the curated
    trait, implementation and regenerated products are unchanged between these commits.
  target_ids:
  - traitmech:000073
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: provenance-only-followup
  name: Committed input and post-QC change verification
  status: passed
  required: true
  summary: All seventeen inspected inputs match committed blobs. Git comparison permits
    only the newly added source note and manifest since full QC; separate uncommitted
    hormogonium work is outside this historical snapshot.
  target_ids:
  - traitmech:000073
  command: uv run python .temp/causal-20261210/inspect_heterocyst_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Exact excerpts and isolated graph checks
  status: passed
  required: true
  summary: Eleven new excerpts match inspected originals. Graph, predicate, protein
    and grounding checks passed. The sole snippet warning belongs to unchanged evidence[1];
    no new warning was suppressed.
  target_ids:
  - traitmech:000073
  command: uv run python .temp/causal-20261210/check_heterocyst_draft.py --with-event
  exit_code: 0
  expected_exit_code: 0
- check_id: writer-audit
  name: Maintained writer audit
  status: passed
  required: true
  summary: Maintained heuristic audit completed; its legacy corpus diagnostics are
    not a blanket assertion that every writer satisfies policy.
  target_ids:
  - traitmech:000073
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/srep16470
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4649674/
  accessed_at: '2026-12-10T18:52:26Z'
  support: supports
  summary: 'All main scientific text, Methods, Table1 and captions read; direct DNA
    complex and synthetic PatS6 binding/inhibition. The full protein–peptide complex
    was not crystallized; molecular dynamics and fluorescence support a proposed allosteric
    model, not an observed trajectory. Supplements/raw data not independently inspected.;
    Original PMC article HTML; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 1ca77c3910d74c94c7220ea14a0f73ff73d54d847be1f43a4c1255beb924631d
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1073/pnas.0400429101
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC387337/
  accessed_at: '2026-12-10T18:52:26Z'
  support: supports
  summary: 'All main scientific text, Methods and captions read. Synthetic PatS5 culture
    perturbation and EMSA support the selected edges. Earlier essential C48 disulfide
    interpretation is challenged by later clean replacements and is not adopted.;
    Original PMC article HTML; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 7abecc28618072f98fa61472d7dc9e3123b78ad3954d86b36cfe91250c639079
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/jb.188.5.1808-1816.2006
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1426565/
  accessed_at: '2026-12-10T18:52:26Z'
  support: supports
  summary: 'All main scientific text, Methods, strain table and captions read. Clean
    hetR deletion and genetic epistasis support a bounded differentiation contribution.
    Some double-mutant/coexpression results are data-not-shown; direct contacts and
    processed signal identity are not inferred.; Original PMC article HTML; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: 67afae12d8b1c977a4f8008069da728e8548ed21f6e786fd094f4e440a65f7f5
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/jb.01241-06
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1899400/
  accessed_at: '2026-12-10T18:54:06Z'
  support: supports
  summary: 'All main scientific text, Methods, mutant table and captions read. Clean
    chromosomal C48A/S152A replacements and DNA-binding assays refute essentiality
    in this background. Turnover confounds preclude a uniquely isolated DNA-binding-to-differentiation
    path.; Original PMC article HTML; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 941b20ae84075916167aaf55ad403fa5ba3bdeaa442629134882ddef77286dcb
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1073/pnas.1106840108
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3121805/
  accessed_at: '2026-12-10T18:54:06Z'
  support: context_only
  summary: 'All main scientific text, Table1 and captions read as comparative structural
    context. Fischerella MV11 protein complements Anabaena, but it is not the PCC
    7120 sequence. DNA/peptide docking and transcription-partner recruitment are models.
    Supplementary methods and raw data not inspected.; Original PMC article HTML;
    timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 08ad81cd022a7ca8e241202bad3919f8f51f2ca4ecb42153ee4ec63d74894493
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:hu2015-heterocyst-f2-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/61e8/4649674/5deaf2629cc9/srep16470-f2.jpg
  accessed_at: '2026-12-10T19:01:47Z'
  support: supports
  summary: 'This selected figure visually inspected with its legend and main Methods:
    Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes,
    or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.;
    Original PMC figure JPEG; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 51b536c470936a8ee4fa3171e8d6e8b0fed499639e7c5c135a0845bd52422539
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:hu2015-heterocyst-f3-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/61e8/4649674/34634fb655b4/srep16470-f3.jpg
  accessed_at: '2026-12-10T19:01:46Z'
  support: supports
  summary: 'This selected figure visually inspected with its legend and main Methods:
    Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes,
    or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.;
    Original PMC figure JPEG; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: e7c951dfcf4f3bd3783a613099ad917f14023f34c28fc1e9fb2ed8612b8f73f6
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:huang2004-heterocyst-fig3-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1be7/387337/01050a78047a/zpq0140444240003.jpg
  accessed_at: '2026-12-10T19:01:46Z'
  support: supports
  summary: 'This selected figure visually inspected with its legend and main Methods:
    Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes,
    or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.;
    Original PMC figure JPEG; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 0be3aee0cc2043b2861ee6ca647d45c8f59db71ad28e20e6b10842bd7397b9a7
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:huang2004-heterocyst-fig8-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1be7/387337/971f62df0333/zpq0140444240008.jpg
  accessed_at: '2026-12-10T19:01:47Z'
  support: supports
  summary: 'This selected figure visually inspected with its legend and main Methods:
    Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes,
    or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.;
    Original PMC figure JPEG; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: b653d7c0f1d487fa94e455b628f92d24b12752895e2d95c937b0afcb56de3865
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:orozco2006-heterocyst-f1-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cfe3/1426565/bb18423db31a/zjb0050655400001.jpg
  accessed_at: '2026-12-10T19:01:47Z'
  support: supports
  summary: 'This selected figure visually inspected with its legend and main Methods:
    Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes,
    or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.;
    Original PMC figure JPEG; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 67c2182cc347b1c3f7bca3e9dc5632c8a46429618776d4556276ec3aef34a679
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:risser2007-heterocyst-f1-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4f53/1899400/ffae1195bd0a/zjb0060766080001.jpg
  accessed_at: '2026-12-10T19:01:47Z'
  support: supports
  summary: 'This selected figure visually inspected with its legend and main Methods:
    Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes,
    or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.;
    Original PMC figure JPEG; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 602997938ad139488a26dfac770075b6de53db74d914e2d73b7c3113aeab157e
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:risser2007-heterocyst-f5-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4f53/1899400/c6d26a09edab/zjb0060766080005.jpg
  accessed_at: '2026-12-10T19:01:47Z'
  support: supports
  summary: 'This selected figure visually inspected with its legend and main Methods:
    Hu2/3 DNA/peptide binding, Huang3/8 PatS5 phenotype/EMSA, Orozco1 genetic phenotypes,
    or Risser1/5 replacement phenotype and DNA binding. No independent raw-data quantitation.;
    Original PMC figure JPEG; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 22074ecde377279938b7e67956e3f829a32a61d172e7034647b81bcc833ede5c
- evidence_id: source-13
  kind: database
  reference: source:interpro:IPR005319-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005319/
  accessed_at: '2026-12-10T19:01:48Z'
  support: context_only
  summary: 'Whole-family identity and member signatures checked. The provider description
    retains disputed early disulfide/protease claims; these annotations are not adopted
    as mechanistic evidence.; Original native ontology API JSON; timestamp basis:
    HTTP retrieval completion'
  snapshot_sha256: eac6dfe1d0dee94a1168e278bb41cc89933b51908d84bf2076044178bea8b7b2
- evidence_id: source-14
  kind: database
  reference: source:quickgo:GO-0043158-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0043158
  accessed_at: '2026-12-10T19:01:48Z'
  support: context_only
  summary: 'Identifier, active status, label, definition and aspect inspected for
    development or molecular-function identity; ontology metadata does not itself
    establish the experimental causal claim.; Original native ontology API JSON; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: d5d0bc1dc0664c605ec610e5a23d0c612a6bcf89420ee7c5f03906cac29aa038
- evidence_id: source-15
  kind: database
  reference: source:quickgo:GO-0003677-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0003677
  accessed_at: '2026-12-10T19:01:48Z'
  support: context_only
  summary: 'Identifier, active status, label, definition and aspect inspected for
    development or molecular-function identity; ontology metadata does not itself
    establish the experimental causal claim.; Original native ontology API JSON; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: b639f048309ed27797a7ea30f83659bcb04611f58e00eb916079522b6942ebe5
- evidence_id: source-16
  kind: database
  reference: source:quickgo:GO-0005515-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0005515
  accessed_at: '2026-12-10T19:01:48Z'
  support: context_only
  summary: 'Protein-binding definition inspected as broader comparison; peptide binding
    GO:0042277 was selected for the synthetic hexapeptide activity.; Original native
    ontology API JSON; timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 5ce2315fa1fc44ff557ffae872517e2d7677ada656c86c42b84f90e828f03406
- evidence_id: source-17
  kind: database
  reference: source:quickgo:GO-0042277-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0042277
  accessed_at: '2026-12-10T19:02:12Z'
  support: context_only
  summary: 'Identifier, active status, label, definition and aspect inspected for
    development or molecular-function identity; ontology metadata does not itself
    establish the experimental causal claim.; Original native ontology API JSON; timestamp
    basis: HTTP retrieval completion'
  snapshot_sha256: ebc67a4bc94e989db2ffd67c31c76e8920164d3b19c9e2ef0210156f472a1d29
- evidence_id: source-18
  kind: database
  reference: source:uniprot:P27709-json
  locator: https://rest.uniprot.org/uniprotkb/P27709.json
  accessed_at: '2026-12-10T18:57:42Z'
  support: context_only
  summary: 'P27709 identity, taxonomy, entry122/sequence3, proteome, 299-residue sequence,
    gene, cross-references and primary citation/structure links inspected. Native
    reference distinguishes original genome sequencing from mechanism experiments;
    not independent experimental-stock sequencing.; Original native UniProt API JSON;
    timestamp basis: HTTP retrieval completion'
  snapshot_sha256: 38c12fcf16c9c96425d8640339637eec4529bceaa4b05bea142b5c64c41ac042
assessments:
- assessment_id: direct-binding
  area: graph
  topic: HetR molecular activities and synthetic PatS6 inhibition
  outcome: supported
  summary: Edges0–3 connect hetr_regulator, hetr_dna_binding, hetr_pats6_binding and
    synthetic_pats6. Hu2015 supplies the full-length protein–DNA complex, sequence-sensitive
    EMSA, solution peptide binding and an isolated hood–PatS6 complex. E253A and D270A/D278A
    retain DNA binding but lose peptide sensitivity. PatS6 is a nonconsumed ligand,
    not an identified natural mature signal. Full-length and isolated-hood affinities
    differ. The simulation/fluorescence allosteric trajectory remains a model; no
    full-length ternary structure is claimed.
  target_ids:
  - traitmech:000073
  evidence_ids:
  - source-1
  - source-6
  - source-7
- assessment_id: genetic-differentiation
  area: graph
  topic: Genetic contribution and the visible morphology
  outcome: supported
  summary: Edges4–5 connect HetR to development and development to the heterocyst
    trait. Orozco clean deletion and Risser complementation/replacements support a
    causal contribution in PCC7120. Genetic epistasis does not identify every direct
    molecular contact. The process-to-trait edge interprets visible differentiation
    and does not establish oxygen concentration, envelope permeability or nitrogenase
    flux. A uniquely isolated DNA-binding-to-differentiation step is not asserted
    because turnover and other functions remain confounded.
  target_ids:
  - traitmech:000073
  evidence_ids:
  - source-3
  - source-4
  - source-10
  - source-14
- assessment_id: pats5-and-contradiction
  area: graph
  topic: Synthetic pentapeptide perturbation and contradictory early models
  outcome: supported
  summary: Edges6–7 use the broader chemical affects relation with explicit inhibitory
    direction. Huang2004 synthetic PatS5 culture perturbation and EMSA support the
    tested inhibition, with an amino-acid-mixture control retaining binding. The culture
    dose is not transferred to PatS6 or treated as a physiological concentration.
    Risser clean chromosomal C48A/S152A replacements retain differentiation, and C48A
    retains DNA binding. These observations contradict early essential disulfide/protease
    interpretations, which are excluded from the graph. Kim Fischerella structure
    is comparative context and not the PCC7120 protein.
  target_ids:
  - traitmech:000073
  evidence_ids:
  - source-2
  - source-4
  - source-5
  - source-8
  - source-9
  - source-11
  - source-12
- assessment_id: identity
  area: grounding
  topic: Family, native protein, constructs and molecular functions
  outcome: supported
  summary: P27709 is reviewed entry122/sequence3, taxon103690, proteomeUP000002483,
    299 residues, hetR/alr2339. Native same-citation links identify Hu PDB4YRV/4YNL.
    PCC7120 source, E.coli expression host, tagged full protein and isolated hood219–299
    are distinct. IPR005319 is a family but its historical protease/disulfide description
    is not adopted as functional evidence. GO0003677 DNA binding, GO0042277 peptide
    binding and GO0043158 development were verified as active appropriate aspects;
    GO0005515 was inspected but not selected. The reference is not experimental-stock
    sequencing.
  target_ids:
  - traitmech:000073
  evidence_ids:
  - source-1
  - source-4
  - source-18
  - source-13
  - source-15
  - source-17
  - source-14
  - source-16
- assessment_id: bounded-scope
  area: scope
  topic: Unresolved natural signals and broader maturation
  outcome: supported
  summary: The added discussion keeps PatS processing/transport and mature-signal
    identity, HetN maintenance, nitrogen sensing, transcriptional separation of function,
    envelope/oxygen protection and nitrogen-fixation branches open for separate primary
    research. Five main papers and seven selected figures were inspected; Kim supplementary
    methods, other supplements and raw data were not independently analyzed. Provider
    research remains discovery provenance. This representative graph does not certify
    every heterocyst pathway or the corpus.
  target_ids:
  - traitmech:000073
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
findings: []
actions: []
links:
- research/heterocyst-causal-curation-2026-12-10.md
- research/heterocyst-causal-sources-2026-12-10.json
- history/records/heterocyst/2026-12-10T190526Z-codex-0cbf86.yaml
limitations:
- Curator self-review only, limited to this representative mechanism and the changed
  graph/protein/discussion fields. No whole-corpus completion or human sign-off is
  implied.
- Native PatS/HetN signal identity, transport, exact allosteric trajectory and downstream
  maturation branches remain unresolved here. Morphology is not a nitrogen-fixation
  assay.
- Five main papers and seven selected figure images were inspected. No independent
  raw-data or supplementary-file analysis; some Orozco genetic observations are data-not-shown.
- Eighteen original files have verified hashes and durable library imports. All eighteen
  captured publication receipts remain pending; no verified shared copy is claimed.
- Unchanged Herrero record evidence[1] retains a visible missing-snippet warning;
  unchanged definition, hierarchy and canonical example were preserved, not re-adjudicated.
- Full QC passed on the scientific source/product commit; the final source revision
  adds only two provenance documents. Separate uncommitted hormogonium curation is
  not assessed by this historical review.
tags:
- microbiology
- heterocyst
- HetR
- PatS
- causal-graphs
```
