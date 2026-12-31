# Heterokaryon incompatibility: conditional HET-s/HET-S mechanism

- Review: 20261215T002922Z-heterokaryon-incompatibility-het-s-membrane
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T23:17:35Z
- Finished UTC: 2026-12-15T00:29:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a conditional fungal prion-triggered membrane mechanism while distinguishing direct reconstitution, fungal cell-death association, inferred mediation, current reference sequences and natural-isolate provenance.

## Scope And Provenance

Whole record, five nodes, four edges, two qualified protein references, one conditional species example, three historical root evidence items, discussions, both histories and affected products.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a0ee1ad3414aa40d9cbd3069260551877c148ed0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000606 | data/traits/physiology/heterokaryon_incompatibility.yaml | maintained | heterokaryon incompatibility |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000606 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000606 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000606 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000606 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000606 | Thirteen selected objects, actual library receipts and six bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000606 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000606 | Two reviewed, sequence-qualified fungal reference proteins passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Postfusion nonself restriction remains distinct from barrage and other death

identity: supported. Targets: traitmech:000606.

The unchanged definition and hierarchy describe restriction of viable vegetative heterokaryons by nonself recognition after fusion. The Podospora route realizes one mechanism without narrowing the class to prions, requiring whole-colony death or equating sexual spore killing and generic senescence with the trait. The historical vic4 barrage counterexample remains explicit; original root evidence is unchanged rather than freshly reauthenticated.

### Heterotypic templating supports activation edge 0

graph: supported. Targets: traitmech:000606.

Original Seuring2012 Figure 4 mixed-isotope NMR supports contact and beta-solenoid templating between the HET-s seed segment and HET-S. Seeded low-temperature vesicle experiments support conditional activation. Visible mixed foci are not themselves established toxic species. Higher-temperature seed-independent activity in reconstitution is retained as a contextual difference, not an assertion that the native fungal reaction lacks prion dependence.

### Reconstituted membrane activity supports edge 1

graph: supported. Targets: traitmech:000606.

Original Figures 1/S1 show membrane defects and calcein leakage. Figures 3/5 distinguish leakage from simple membrane binding with truncation and variant controls. Lipid composition, temperature, time and concentrations limit interpretation. Detergent complexes and predicted helices do not supply native pore stoichiometry. Internal residue/mutation discrepancies and unstable-variant behavior are documented instead of silently repaired.

### Edge 2 is an explicit mechanistic inference

graph: supported. Targets: traitmech:000606.

The curated contribution connects reconstituted membrane damage to the fungal death response as a supported model, not an isolated native membrane-repair intervention. Mathur Figure 7 associates peripheral HET-S with vital-dye uptake in fused fungal compartments; localization alone is not proven sufficient. Figure 9 uses engineered yeast variants. Greenwald main text reports fungal PFD/insertion perturbations, but inaccessible supplemental tables prevent importing scoring denominators. Dimerization and unfolding were not experimentally linked there.

### Localized incompatible fusion-cell death realizes edge 3

graph: supported. Targets: traitmech:000606.

Tagged Podospora delta-het-s transformants were confronted for 24 hours at 25 C. The native Figure 7 shows peripheral HET-S with PI uptake; 261/262 versus 2/172 are compartment observations, not independent replicate counts. Death in this nonself encounter limits the viable fused state. The graph does not equate a barrage alone, mere aggregate formation or unrelated cell death with heterokaryon incompatibility.

### Exact big-S sequence and qualified little-s seed reference

grounding: supported. Targets: traitmech:000606.

B2ACC7 is reviewed, entry 55/sequence 1, strain 515849, proteome UP000001197, and matches all 289 published big-S residues. Q03689 is reviewed, entry 85/sequence 3, current species 2587412; its 218-289 segment matches the published seed segment, while position 70 differs. Whole experimental-allele or stock identity is not asserted. HeLo/prion domains and broader superfamilies do not establish the identity/conformation of the complete protein nodes; reviewed labels and taxon-paired examples preserve those semantics.

### Natural-isolate provenance supports a conditional species exemplar

evidence: supported. Targets: traitmech:000606.

Debets2012 selected official text describes herbivore-feces isolates near Wageningen and sequential contact/transmission and genetic tests separating prion and allelic states. Native taxonomy independently resolves species 2587412 and alias 5145. The example does not assign a uniform response to all isolates or identify them with laboratory S stocks. The Figure 3A count reversal is retained and no frequency is imported. Original Debets figure pixels and supplemental isolate data remain uninspected.

### Representations, scoped inspections and exact-commit checks

provenance: supported. Targets: traitmech:000606.

Thirteen selected objects comprise twelve native originals and one derived official-text object. Six new literal occurrences total 26 words across two publications, within each source budget; all three root excerpts retain historical scope. Actual publication states are {'pending': 12, 'shared': 1}; pending is not shared. Guarded curation, per-record and repository histories, maintained products, focused live protein checks and full QC passed at the source commit. This is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pbio.1001451; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3531502/fullTextXML | supports | Read native identity, license, abstracts, all 70 body paragraphs including main and supplemental captions, all eight main-figure captions, seven supplement filenames and bibliography entries 9, 12, 14, 21 and 24. Original image pixels, supplemental PDF contents, raw data and the cited native fungal studies remain uninspected at this canary. |
| source-2 | source:pmc:PMC3531502:supplementaryFiles-zip; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3531502/supplementaryFiles | supports | Read and visually inspected all eight main JPEG figures and all seven one-page supplement PDFs, including the sequence alignment, variant table, NMR parameter table and explanatory Text S1. The original embedded S4 alignment JPEG was also viewed. No raw-data reconstruction or image-forensics assessment. |
| source-3 | doi:10.1128/mcb.06125-11; https://pmc.ncbi.nlm.nih.gov/articles/PMC3255711/ | supports | Read native citation metadata, copyright, abstract, Methods, Results and Discussion through B133, all eleven main-figure captions, and Table 1. Original figures 7 and 9 were viewed. Other nine figure images, unshown data, raw datasets, image forensics and earlier cited experimental papers are outside this assessment. |
| source-4 | source:pmc:PMC3255711:figure-7-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/044b/3255711/31ce24afad8e/zmb9991093320007.jpg | supports | Original Figure 7 viewed together with native caption, Methods and Results. Read native citation metadata, copyright, abstract, Methods, Results and Discussion through B133, all eleven main-figure captions, and Table 1. Original figures 7 and 9 were viewed. Other nine figure images, unshown data, raw datasets, image forensics and earlier cited experimental papers are outside this assessment. |
| source-5 | source:pmc:PMC3255711:figure-9-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/044b/3255711/17e53055dd9a/zmb9991093320009.jpg | supports | Original Figure 9 viewed together with native caption, Methods and Results. Read native citation metadata, copyright, abstract, Methods, Results and Discussion through B133, all eleven main-figure captions, and Table 1. Original figures 7 and 9 were viewed. Other nine figure images, unshown data, raw datasets, image forensics and earlier cited experimental papers are outside this assessment. |
| source-6 | source:uniprot:B2ACC7-json; https://rest.uniprot.org/uniprotkb/B2ACC7.json | context_only | Read both UniProt entries for identity, sequence, entry/sequence versions, organism, genes, comments, features, selected genomic/domain/structure/proteome cross-references and all citation titles/identifiers/reference-position and strain fields. Read all three native taxonomy responses. Compare the manually transcribed original S4 alignment; no experimental stock resequencing or raw-structure reanalysis. |
| source-7 | source:uniprot:Q03689-json; https://rest.uniprot.org/uniprotkb/Q03689.json | context_only | Read both UniProt entries for identity, sequence, entry/sequence versions, organism, genes, comments, features, selected genomic/domain/structure/proteome cross-references and all citation titles/identifiers/reference-position and strain fields. Read all three native taxonomy responses. Compare the manually transcribed original S4 alignment; no experimental stock resequencing or raw-structure reanalysis. |
| source-8 | source:ncbi:taxonomy:515849-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Read both UniProt entries for identity, sequence, entry/sequence versions, organism, genes, comments, features, selected genomic/domain/structure/proteome cross-references and all citation titles/identifiers/reference-position and strain fields. Read all three native taxonomy responses. Compare the manually transcribed original S4 alignment; no experimental stock resequencing or raw-structure reanalysis. |
| source-9 | source:ncbi:taxonomy:2587412-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Read both UniProt entries for identity, sequence, entry/sequence versions, organism, genes, comments, features, selected genomic/domain/structure/proteome cross-references and all citation titles/identifiers/reference-position and strain fields. Read all three native taxonomy responses. Compare the manually transcribed original S4 alignment; no experimental stock resequencing or raw-structure reanalysis. |
| source-10 | source:ncbi:taxonomy:5145-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi | context_only | Read both UniProt entries for identity, sequence, entry/sequence versions, organism, genes, comments, features, selected genomic/domain/structure/proteome cross-references and all citation titles/identifiers/reference-position and strain fields. Read all three native taxonomy responses. Compare the manually transcribed original S4 alignment; no experimental stock resequencing or raw-structure reanalysis. |
| source-11 | source:web:hetero-natural2012-official-extraction; https://pmc.ncbi.nlm.nih.gov/articles/PMC3387057/ | supports | Read the captured official identity/abstract, natural-isolate origin and culture Methods, somatic and sexual genotyping Methods, storage/prion-transmission Results, fresh-isolate paragraph and relevant figure captions. Selected tool text is incomplete. Original article bytes, figure pixels, supplementary Table S1 and Figures S1/S2, raw data and complete population/plasmid statistics were not inspected. No biological claim is based on the rejected access-ladder page. |
| source-12 | doi:10.1016/j.molcel.2010.05.019; https://pmc.ncbi.nlm.nih.gov/articles/PMC3507513/ | supports | Read native author-manuscript citation metadata, all text blocks B0-B118, including all main Results/Discussion/Experimental Procedures, six figure captions, Table 1 and the CD equation table. B60 was recovered separately after output truncation. Original image pixels, eight supplemental figures, three supplemental tables and supplemental experimental procedures remain uninspected at this canary. No raw structural-data or kinetics reanalysis. |
| source-13 | source:pmc:PMC3507513:figure-5-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e1d9/3507513/d7ab6a138c66/nihms382772f5.jpg | supports | Viewed original Figure 5, including all three columns of HET-s-RFP, HET-S-GFP, merged and bright-field rows, against native caption and Methods. Other five main images and the supplemental Methods, eight figures and three tables remain uninspected. Read all native article text previously. No image-forensics or raw-data reanalysis. |

## Limits And Additional Notes

- The membrane-to-death edge is an explicit mechanistic inference joining reconstituted leakage, variant comparisons and native fungal vital-dye association. Selective membrane repair/rescue and direct native fungal pore structure were not demonstrated by the inspected experiments.
- Membrane binding and leakage are distinct. Apparent detergent oligomer sizes do not establish native pore stoichiometry, and visible mixed aggregates are not equated with the toxic species.
- The current Q03689 whole sequence differs at residue70 from the published alignment; only the tested 218-289 seed segment is exact. B2ACC7 matches the published full big-S sequence without proving experimental stock identity.
- Mathur2012 original Figures 7/9 were viewed; its other original image pixels were not. Greenwald2010 original Figure 5 and all main text were read, but its other figure pixels and supplemental mutant tables were inaccessible.
- The natural-isolate source is selected official-article tool text, not original article bytes or figure pixels. A Figure 3A allele-count inconsistency is retained; no cohort frequency, universal fitness benefit or uniform species phenotype is imported.
- The three prior root citations retain historical abstract-only scope. Their original full texts were not reacquired or freshly assessed.
- Rejected nominal PDFs, non-OA ZIP errors and challenge pages were preserved privately and excluded from scientific evidence. Coustou1997 remained an unassessed lead after access failures.
- All original Seuring2012 figures and supplemental pages were reviewed. Internal residue/mutation naming discrepancies, assay temperature/time differences and unstable variant phenotypes are retained in the source findings. Raw data and image forensics were not reanalyzed.
- The graph is representative of a specific Podospora allelic/prion-state system, not every fungal heterokaryon incompatibility pathway, sexual spore killing, generic senescence or a universal apoptosis mechanism.
- CBORG budget failures persisted; prior recorded attempts were not retried without a changed condition. Bounded notice searches do not establish exhaustive literature coverage.
- Library publication is reported from actual selected receipts. A durable pending import is not called shared. This is author self-review without independent human or agent sign-off.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T002922Z-heterokaryon-incompatibility-het-s-membrane
kind: record
repository: culturebotai/TraitMech
title: 'Heterokaryon incompatibility: conditional HET-s/HET-S mechanism'
started_at: '2026-12-14T23:17:35Z'
finished_at: '2026-12-15T00:29:22Z'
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
summary: Assess a conditional fungal prion-triggered membrane mechanism while distinguishing
  direct reconstitution, fungal cell-death association, inferred mediation, current
  reference sequences and natural-isolate provenance.
source:
  git_revision: a0ee1ad3414aa40d9cbd3069260551877c148ed0
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: ee9770dd24783ba175014b2778990455c71ef57e400962bc9cd0649eff3e8eb2
    role: context
  - path: app/dashboard/priority.json
    sha256: 01dedf0766bf4319e45d0bf7dfec6490538487aff667ffcdc70850a42c64dd6c
    role: context
  - path: app/discussions/data.js
    sha256: 4461fa40113d08a9af1073848aaac5c53c57d9efdf39da56bba76270e71de124
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/heterokaryon_incompatibility.yaml
    sha256: fdebb98fe12a91f90bbadf4358e0f068255ae809c60d69edf74b82017124834e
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
  - path: history/records/heterokaryon_incompatibility/2026-12-15T000739Z-codex-5f24e1.yaml
    sha256: a687d0d8054f65945fe0875977b29a8b41a4d604b803439925b47b361f87e8c4
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 104c7809ac952dabd9eb5ddcc6207524b4e6d15f62a9a5c468e9a774aeec74ae
    role: context
  - path: pages/category/physiology.html
    sha256: 0ea929b100fc2e4499a95f36338e0abd3f2be29cab091f7ad17855e07400e045
    role: context
  - path: pages/data/traits.json
    sha256: ba9fd2765e63756a6e5c2c0e2497a624deeb23b44b840bec56525aaa7d95bdcf
    role: context
  - path: pages/traits/physiology/heterokaryon_incompatibility.html
    sha256: 1d750e21607640643b6d942aefbb7264fe1ad53798b8546e418b43ee3e20c59b
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: f5ad65d8b3fb2b33475f99a0b113fa356e4a8012743b522cba7b74c8274f59c3
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 744ab244542fd0d1720a52b2619b0ca49085fd9ff2ab30624ac03b6bb3867bfb
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 1b1462c69ffb27e7293be094e0912d1a2adf3a58efa39821ebe5716de7659bb4
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3ae6d2a70890d62625e924d30756fe7891e4ceca1575f0399a9eaac38ae4f896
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
    sha256: c44fc851e9b5226c95a39df3c513c8890cb064468a33fe113f6da2b8a6084d60
    role: context
  - path: research/heterokaryon-incompatibility-causal-research-2026-12-14.md
    sha256: 921e2acfa7f94aa5d09b48140a86b202c22be07e93c4c4925374edc79217df9e
    role: context
  - path: research/heterokaryon-incompatibility-causal-sources-2026-12-14.json
    sha256: 14786545b1aff27d9e10e41b062b6f2ac7217dad4fdadfa4bbe293ec268ec243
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
- target_id: traitmech:000606
  path: data/traits/physiology/heterokaryon_incompatibility.yaml
  label: heterokaryon incompatibility
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record, five nodes, four edges, two qualified protein references,
    one conditional species example, three historical root evidence items, discussions,
    both histories and affected products.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000606
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected source components
    reason: Raw data, image forensics, experimental-stock resequencing, Mathur2012
      images other than Figures 7/9, Greenwald2010 images other than Figure 5 and
      its supplemental Methods/figures/tables, and Debets2012 original article bytes,
      figure pixels and supplements.
  - target: Mechanistic extrapolation
    reason: No exact native pore or oligomer stoichiometry, demonstrated selective
      membrane rescue, obligatory dimer pathway, native chaperone requirement, universal
      fungal mechanism or metazoan apoptosis chain is asserted.
  - target: Historical source and comprehensive surveillance
    reason: The three prior root citations retain historical abstract-only evidence.
      Coustou1997 was not assessed. Bounded notice searches and CBORG budget failures
      do not establish exhaustive literature clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000606
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000606
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000606
  command: uv run --offline python .temp/causal-20261210/inspect_hetero_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000606
  command: uv run --offline python .temp/causal-20261210/verify_hetero_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Thirteen selected objects, actual library receipts and six bounded excerpts
    verified with representation limits.
  target_ids:
  - traitmech:000606
  command: uv run --offline python .temp/causal-20261210/verify_hetero_sources.py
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
  - traitmech:000606
  command: uv run --offline python .temp/causal-20261210/check_hetero_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Two reviewed, sequence-qualified fungal reference proteins passed the live
    audit with explicit historical construct limits.
  target_ids:
  - traitmech:000606
  command: uv run --offline python .temp/causal-20261210/run_hetero_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pbio.1001451
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3531502/fullTextXML
  accessed_at: '2026-12-15T00:06:46.729042Z'
  support: supports
  summary: Read native identity, license, abstracts, all 70 body paragraphs including
    main and supplemental captions, all eight main-figure captions, seven supplement
    filenames and bibliography entries 9, 12, 14, 21 and 24. Original image pixels,
    supplemental PDF contents, raw data and the cited native fungal studies remain
    uninspected at this canary.
  snapshot_sha256: f3ebb1fb957ef3e7acad271e9b6a29509c48465f0b9692e3b4f6b0ac592a15fc
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:PMC3531502:supplementaryFiles-zip
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3531502/supplementaryFiles
  accessed_at: '2026-12-15T00:06:46.745512Z'
  support: supports
  summary: Read and visually inspected all eight main JPEG figures and all seven one-page
    supplement PDFs, including the sequence alignment, variant table, NMR parameter
    table and explanatory Text S1. The original embedded S4 alignment JPEG was also
    viewed. No raw-data reconstruction or image-forensics assessment.
  snapshot_sha256: a14e2699b3e48675cb07c7d4a2eb8642438e99c0fee6a8504e4a79450b6b44ff
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/mcb.06125-11
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3255711/
  accessed_at: '2026-12-15T00:06:46.747627Z'
  support: supports
  summary: Read native citation metadata, copyright, abstract, Methods, Results and
    Discussion through B133, all eleven main-figure captions, and Table 1. Original
    figures 7 and 9 were viewed. Other nine figure images, unshown data, raw datasets,
    image forensics and earlier cited experimental papers are outside this assessment.
  snapshot_sha256: c45465070542dbc8e2681f7ebf82fc89a9cb7bfa66ef78ac0126ca79c3468d56
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:PMC3255711:figure-7-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/044b/3255711/31ce24afad8e/zmb9991093320007.jpg
  accessed_at: '2026-12-15T00:06:46.749443Z'
  support: supports
  summary: Original Figure 7 viewed together with native caption, Methods and Results.
    Read native citation metadata, copyright, abstract, Methods, Results and Discussion
    through B133, all eleven main-figure captions, and Table 1. Original figures 7
    and 9 were viewed. Other nine figure images, unshown data, raw datasets, image
    forensics and earlier cited experimental papers are outside this assessment.
  snapshot_sha256: 1621535137d6e8d4bf686950d8611aacc42fd7fb38548b1ca96758110a409974
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:PMC3255711:figure-9-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/044b/3255711/17e53055dd9a/zmb9991093320009.jpg
  accessed_at: '2026-12-15T00:06:46.750659Z'
  support: supports
  summary: Original Figure 9 viewed together with native caption, Methods and Results.
    Read native citation metadata, copyright, abstract, Methods, Results and Discussion
    through B133, all eleven main-figure captions, and Table 1. Original figures 7
    and 9 were viewed. Other nine figure images, unshown data, raw datasets, image
    forensics and earlier cited experimental papers are outside this assessment.
  snapshot_sha256: 2c57c6e04b61fd6590696b28b5ea988868bc28f26ca3a789031ef1b4002299ca
- evidence_id: source-6
  kind: database
  reference: source:uniprot:B2ACC7-json
  locator: https://rest.uniprot.org/uniprotkb/B2ACC7.json
  accessed_at: '2026-12-15T00:06:46.751547Z'
  support: context_only
  summary: Read both UniProt entries for identity, sequence, entry/sequence versions,
    organism, genes, comments, features, selected genomic/domain/structure/proteome
    cross-references and all citation titles/identifiers/reference-position and strain
    fields. Read all three native taxonomy responses. Compare the manually transcribed
    original S4 alignment; no experimental stock resequencing or raw-structure reanalysis.
  snapshot_sha256: 8aa86c16c5f993fde57f89d832232d02e6f417798e9a472a32e45c9625aa3577
- evidence_id: source-7
  kind: database
  reference: source:uniprot:Q03689-json
  locator: https://rest.uniprot.org/uniprotkb/Q03689.json
  accessed_at: '2026-12-15T00:06:46.752430Z'
  support: context_only
  summary: Read both UniProt entries for identity, sequence, entry/sequence versions,
    organism, genes, comments, features, selected genomic/domain/structure/proteome
    cross-references and all citation titles/identifiers/reference-position and strain
    fields. Read all three native taxonomy responses. Compare the manually transcribed
    original S4 alignment; no experimental stock resequencing or raw-structure reanalysis.
  snapshot_sha256: 3d84606806fa24d9267c5177533baab4b8d6e5f156e602c421a274fe0f5b9725
- evidence_id: source-8
  kind: database
  reference: source:ncbi:taxonomy:515849-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-15T00:06:46.753283Z'
  support: context_only
  summary: Read both UniProt entries for identity, sequence, entry/sequence versions,
    organism, genes, comments, features, selected genomic/domain/structure/proteome
    cross-references and all citation titles/identifiers/reference-position and strain
    fields. Read all three native taxonomy responses. Compare the manually transcribed
    original S4 alignment; no experimental stock resequencing or raw-structure reanalysis.
  snapshot_sha256: a5d8423f061ca5e4f1b4b3aff34a89137d44974c55746f5799e0931e5c64095c
- evidence_id: source-9
  kind: database
  reference: source:ncbi:taxonomy:2587412-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-15T00:06:46.754186Z'
  support: context_only
  summary: Read both UniProt entries for identity, sequence, entry/sequence versions,
    organism, genes, comments, features, selected genomic/domain/structure/proteome
    cross-references and all citation titles/identifiers/reference-position and strain
    fields. Read all three native taxonomy responses. Compare the manually transcribed
    original S4 alignment; no experimental stock resequencing or raw-structure reanalysis.
  snapshot_sha256: 3e99af49964eee44c69a366e10f7b06fe90498fea4e92989dabb1faa42417eb0
- evidence_id: source-10
  kind: database
  reference: source:ncbi:taxonomy:5145-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  accessed_at: '2026-12-15T00:06:46.755045Z'
  support: context_only
  summary: Read both UniProt entries for identity, sequence, entry/sequence versions,
    organism, genes, comments, features, selected genomic/domain/structure/proteome
    cross-references and all citation titles/identifiers/reference-position and strain
    fields. Read all three native taxonomy responses. Compare the manually transcribed
    original S4 alignment; no experimental stock resequencing or raw-structure reanalysis.
  snapshot_sha256: ee81f6f785414ed63468e4de512244f17f25393c963bef7a9164ffef2f3050ac
- evidence_id: source-11
  kind: primary_source
  reference: source:web:hetero-natural2012-official-extraction
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3387057/
  accessed_at: '2026-12-15T00:06:46.756301Z'
  support: supports
  summary: Read the captured official identity/abstract, natural-isolate origin and
    culture Methods, somatic and sexual genotyping Methods, storage/prion-transmission
    Results, fresh-isolate paragraph and relevant figure captions. Selected tool text
    is incomplete. Original article bytes, figure pixels, supplementary Table S1 and
    Figures S1/S2, raw data and complete population/plasmid statistics were not inspected.
    No biological claim is based on the rejected access-ladder page.
  snapshot_sha256: 25394cca47b3908c8da4f0a5cf684fa3e52d48d266452948dc6c4a88dfc33ef7
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1016/j.molcel.2010.05.019
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3507513/
  accessed_at: '2026-12-15T00:06:46.758484Z'
  support: supports
  summary: Read native author-manuscript citation metadata, all text blocks B0-B118,
    including all main Results/Discussion/Experimental Procedures, six figure captions,
    Table 1 and the CD equation table. B60 was recovered separately after output truncation.
    Original image pixels, eight supplemental figures, three supplemental tables and
    supplemental experimental procedures remain uninspected at this canary. No raw
    structural-data or kinetics reanalysis.
  snapshot_sha256: 260867cb02f891a16cca35824961ec81a152f2400eb6d325d28fd56933dd8af3
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:PMC3507513:figure-5-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e1d9/3507513/d7ab6a138c66/nihms382772f5.jpg
  accessed_at: '2026-12-15T00:06:46.759796Z'
  support: supports
  summary: Viewed original Figure 5, including all three columns of HET-s-RFP, HET-S-GFP,
    merged and bright-field rows, against native caption and Methods. Other five main
    images and the supplemental Methods, eight figures and three tables remain uninspected.
    Read all native article text previously. No image-forensics or raw-data reanalysis.
  snapshot_sha256: 8a82aa1bf13fa3452121a3a8bfd1781507741a7f0195f484afb7562d360aa2a9
assessments:
- assessment_id: identity
  area: identity
  topic: Postfusion nonself restriction remains distinct from barrage and other death
  outcome: supported
  summary: The unchanged definition and hierarchy describe restriction of viable vegetative
    heterokaryons by nonself recognition after fusion. The Podospora route realizes
    one mechanism without narrowing the class to prions, requiring whole-colony death
    or equating sexual spore killing and generic senescence with the trait. The historical
    vic4 barrage counterexample remains explicit; original root evidence is unchanged
    rather than freshly reauthenticated.
  target_ids:
  - traitmech:000606
  evidence_ids:
  - source-3
  - source-11
- assessment_id: amyloid-trigger
  area: graph
  topic: Heterotypic templating supports activation edge 0
  outcome: supported
  summary: Original Seuring2012 Figure 4 mixed-isotope NMR supports contact and beta-solenoid
    templating between the HET-s seed segment and HET-S. Seeded low-temperature vesicle
    experiments support conditional activation. Visible mixed foci are not themselves
    established toxic species. Higher-temperature seed-independent activity in reconstitution
    is retained as a contextual difference, not an assertion that the native fungal
    reaction lacks prion dependence.
  target_ids:
  - traitmech:000606
  evidence_ids:
  - source-1
  - source-2
  - source-3
- assessment_id: permeabilization
  area: graph
  topic: Reconstituted membrane activity supports edge 1
  outcome: supported
  summary: Original Figures 1/S1 show membrane defects and calcein leakage. Figures
    3/5 distinguish leakage from simple membrane binding with truncation and variant
    controls. Lipid composition, temperature, time and concentrations limit interpretation.
    Detergent complexes and predicted helices do not supply native pore stoichiometry.
    Internal residue/mutation discrepancies and unstable-variant behavior are documented
    instead of silently repaired.
  target_ids:
  - traitmech:000606
  evidence_ids:
  - source-1
  - source-2
- assessment_id: death-inference
  area: graph
  topic: Edge 2 is an explicit mechanistic inference
  outcome: supported
  summary: The curated contribution connects reconstituted membrane damage to the
    fungal death response as a supported model, not an isolated native membrane-repair
    intervention. Mathur Figure 7 associates peripheral HET-S with vital-dye uptake
    in fused fungal compartments; localization alone is not proven sufficient. Figure
    9 uses engineered yeast variants. Greenwald main text reports fungal PFD/insertion
    perturbations, but inaccessible supplemental tables prevent importing scoring
    denominators. Dimerization and unfolding were not experimentally linked there.
  target_ids:
  - traitmech:000606
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-12
  - source-13
- assessment_id: phenotype-realization
  area: graph
  topic: Localized incompatible fusion-cell death realizes edge 3
  outcome: supported
  summary: Tagged Podospora delta-het-s transformants were confronted for 24 hours
    at 25 C. The native Figure 7 shows peripheral HET-S with PI uptake; 261/262 versus
    2/172 are compartment observations, not independent replicate counts. Death in
    this nonself encounter limits the viable fused state. The graph does not equate
    a barrage alone, mere aggregate formation or unrelated cell death with heterokaryon
    incompatibility.
  target_ids:
  - traitmech:000606
  evidence_ids:
  - source-3
  - source-4
  - source-11
- assessment_id: protein-reference
  area: grounding
  topic: Exact big-S sequence and qualified little-s seed reference
  outcome: supported
  summary: B2ACC7 is reviewed, entry 55/sequence 1, strain 515849, proteome UP000001197,
    and matches all 289 published big-S residues. Q03689 is reviewed, entry 85/sequence
    3, current species 2587412; its 218-289 segment matches the published seed segment,
    while position 70 differs. Whole experimental-allele or stock identity is not
    asserted. HeLo/prion domains and broader superfamilies do not establish the identity/conformation
    of the complete protein nodes; reviewed labels and taxon-paired examples preserve
    those semantics.
  target_ids:
  - traitmech:000606
  evidence_ids:
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-2
- assessment_id: canonical-example
  area: evidence
  topic: Natural-isolate provenance supports a conditional species exemplar
  outcome: supported
  summary: Debets2012 selected official text describes herbivore-feces isolates near
    Wageningen and sequential contact/transmission and genetic tests separating prion
    and allelic states. Native taxonomy independently resolves species 2587412 and
    alias 5145. The example does not assign a uniform response to all isolates or
    identify them with laboratory S stocks. The Figure 3A count reversal is retained
    and no frequency is imported. Original Debets figure pixels and supplemental isolate
    data remain uninspected.
  target_ids:
  - traitmech:000606
  evidence_ids:
  - source-11
  - source-9
  - source-10
- assessment_id: provenance
  area: provenance
  topic: Representations, scoped inspections and exact-commit checks
  outcome: supported
  summary: 'Thirteen selected objects comprise twelve native originals and one derived
    official-text object. Six new literal occurrences total 26 words across two publications,
    within each source budget; all three root excerpts retain historical scope. Actual
    publication states are {''pending'': 12, ''shared'': 1}; pending is not shared.
    Guarded curation, per-record and repository histories, maintained products, focused
    live protein checks and full QC passed at the source commit. This is author self-review.'
  target_ids:
  - traitmech:000606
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
findings: []
actions: []
links:
- research/heterokaryon-incompatibility-causal-sources-2026-12-14.json
- research/heterokaryon-incompatibility-causal-research-2026-12-14.md
- history/records/heterokaryon_incompatibility/2026-12-15T000739Z-codex-5f24e1.yaml
limitations:
- The membrane-to-death edge is an explicit mechanistic inference joining reconstituted
  leakage, variant comparisons and native fungal vital-dye association. Selective
  membrane repair/rescue and direct native fungal pore structure were not demonstrated
  by the inspected experiments.
- Membrane binding and leakage are distinct. Apparent detergent oligomer sizes do
  not establish native pore stoichiometry, and visible mixed aggregates are not equated
  with the toxic species.
- The current Q03689 whole sequence differs at residue70 from the published alignment;
  only the tested 218-289 seed segment is exact. B2ACC7 matches the published full
  big-S sequence without proving experimental stock identity.
- Mathur2012 original Figures 7/9 were viewed; its other original image pixels were
  not. Greenwald2010 original Figure 5 and all main text were read, but its other
  figure pixels and supplemental mutant tables were inaccessible.
- The natural-isolate source is selected official-article tool text, not original
  article bytes or figure pixels. A Figure 3A allele-count inconsistency is retained;
  no cohort frequency, universal fitness benefit or uniform species phenotype is imported.
- The three prior root citations retain historical abstract-only scope. Their original
  full texts were not reacquired or freshly assessed.
- Rejected nominal PDFs, non-OA ZIP errors and challenge pages were preserved privately
  and excluded from scientific evidence. Coustou1997 remained an unassessed lead after
  access failures.
- All original Seuring2012 figures and supplemental pages were reviewed. Internal
  residue/mutation naming discrepancies, assay temperature/time differences and unstable
  variant phenotypes are retained in the source findings. Raw data and image forensics
  were not reanalyzed.
- The graph is representative of a specific Podospora allelic/prion-state system,
  not every fungal heterokaryon incompatibility pathway, sexual spore killing, generic
  senescence or a universal apoptosis mechanism.
- CBORG budget failures persisted; prior recorded attempts were not retried without
  a changed condition. Bounded notice searches do not establish exhaustive literature
  coverage.
- Library publication is reported from actual selected receipts. A durable pending
  import is not called shared. This is author self-review without independent human
  or agent sign-off.
tags:
- microbiology
- heterokaryon-incompatibility
- prion
- primary-evidence
```
