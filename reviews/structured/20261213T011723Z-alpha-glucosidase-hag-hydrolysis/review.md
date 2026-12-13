# Alpha-glucosidase: HaG chemistry, potassium activation and protein identity

- Review: 20261213T011723Z-alpha-glucosidase-hag-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T00:23:30Z
- Finished UTC: 2026-12-13T01:17:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the representative retaining HaG hydrolysis graph and conditional potassium effect, exact protein-reference route, assay chemistry and source boundaries, while preserving separate API ZYM phenotype evidence.

## Scope And Provenance

Complete record, all seven nodes and six edges, source evidence, protein example, discussions, history and affected generated products.

Selection: One complete microbial enzyme-activity record with a representative mechanism; no whole-family or whole-corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9cdddb9d8a1d0e8683e446c73364d1e53f2c309e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000145 | data/traits/physiology/alpha_glucosidase_activity.yaml | maintained | alpha-glucosidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000145 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000145 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000145 | Public inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000145 | Rendered scientific fields agree; unrelated protein uses, mapping owners and ontology lock remain unchanged. |
| source-integrity | passed | True | traitmech:000145 | Fifteen source objects and thirteen exact excerpts verify. RCSB construct provenance supplements the unchanged validated draft; library publication remains pending. |
| candidate-science | passed | True | traitmech:000145 | Maintained graph, predicate, snippet, anchor, schema and grounding checks passed. |
| focused-uniprot | passed | True | traitmech:000145 | H3K096 accession, taxon, status, versions and protein-level experimental-structure/citation links passed. |

## Scientific And Domain Assessments

### Organism phenotype and retained hierarchy

identity: supported. Targets: traitmech:000145.

The complete record denotes enzyme production/activity, retains its PROPOSED identifier, phenotype parent and F.corallicola canonical example. Primary API ZYM observations support the definition without resolving a protein or product anomer. GO0090599 is a molecular function rather than an equivalent organism-phenotype xref.

### Native enzyme, assayed function and phenotype

graph: supported. Targets: traitmech:000145.

Nodes aglu_hag_enzyme/aglu_catalytic_function/aglu_activity_phenotype and edges0/5 connect native H11 enzyme purification, maltose activity and organism production. HaG is reviewed label-only because broad GH13/domain identifiers do not exactly denote it. H11 activity is representative, not a protein assignment to the independent API ZYM taxa.

### Maltose hydrolysis and glucose readout

graph: supported. Targets: traitmech:000145.

Edges1–3 identify supplied maltose, inferred hydrolytic water and measured glucose. One maltose plus one water yields two neutral D-glucose molecules; graph notes encode multiplicity. Initial retention at the cleaved linkage is enzyme-class interpretation, distinct from unmeasured initial anomers, the substrate reducing end and later equilibration. Chemical identities are exact at the declared class level.

### Conditional potassium enhancement

graph: supported. Targets: traitmech:000145.

Edge4 identifies K+ as a nonessential positive influence under the tested conditions, supplied as KCl. Table2 reports601% activity at10mM. Concentration-dependent fits support enhancement without proving a binding site or universal requirement. At least two measurements with&lt;5%SD does not establish independent cultures. Structural Mg binding is not evidence of Mg activation.

### Native reference and experimental construct

grounding: supported. Targets: traitmech:000145.

H3K096 entry53/sequence1 is an unreviewed538-residue H11 reference with protein-level evidence. Published peptides match; AB663683/BAL49684.1 is a native citation link, with no independent full ENA sequence comparison. Native UniProt ties experimental PDB3WY1 to the same primary2015 citation. RCSB verifies source organism, E.coli BL21(DE3) expression, no declared mutation and2.15A diffraction. Native assay enzyme, recombinant structural protein and mutant structures remain distinct; not every deposited residue is modeled.

### Retaining versus inverting glucosidase scope

grounding: supported. Targets: traitmech:000145.

Brown2024 was assessed as a candidate lead. Native G8JZS4 denotes EC3.2.1.3 beta-glucose release; GO0004339 explicitly differs from retaining GO0090599. Broad IPR052720 and its unchecked LLM description do not justify forcing SusB into this graph. This excludes the selected candidate, not every GH97 member. Growth, transport, acarbose and oligomer-rescue interpretations were not imported.

### Assays, native role and structural access

completeness: supported. Targets: traitmech:000145.

All six represented relationships have bounded support. Native substrate/induction/growth benefit, osmoprotection and atomic mechanism remain open. Mixed starch culture does not establish sole-carbon growth; H11 physiology is negative for sugar utilization and starch hydrolysis. API panels support separate phenotype occurrences. Primary2012 table/caption inconsistencies and abstract-only2015 access are retained; no residue-level or ion-site edge is added.

### Guarded write and exact-source validation

provenance: supported. Targets: traitmech:000145.

Fifteen distinct source objects and immutable library records verify, with thirteen exact evidence occurrences. The guarded event, append-only history, maintained regeneration, live protein audit, rendered-product checks and exact committed-source QC passed. Candidate sources and failed access attempts remain explicit. Drive publication is pending; no paid research, independent sign-off or status promotion is implied.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/mbio.01506-24; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11633381/fullTextXML | context_only | Native JATS identity/license, abstract, Introduction/Figure1/Table1, Results2.5–2.7/Figures6–7/Table4, complete Discussion/Figure9, Methods4.1–4.3,4.6–4.7,4.10 and references38–41 read. Other Results/Methods, figure pixels, supplementary files and raw data not inspected. |
| source-2 | doi:10.1371/journal.pone.0322500; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12080928/fullTextXML | supports | Native JATS identifiers/license and full Methods isolation/culture and phenotype sections, Results phenotype section, and Flexibacterium corallicola species description read. Other taxonomic/genomic analyses, figures and supplements not assessed. |
| source-3 | doi:10.3390/microorganisms13092005; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12472934/fullTextXML | supports | Native JATS identifiers/license; Methods2.1/2.5; Results3.1/Table1 and complete species description3.8 read. Other genomic sections, figures and supplements not assessed. |
| source-4 | source:uniprot:G8JZS4-json; https://rest.uniprot.org/uniprotkb/G8JZS4.json | context_only | Native accession/status/version, organism, gene, full sequence, comments, catalytic/cofactor/mutagenesis features, references, and selected EMBL/PDB/Proteomes/GO/InterPro/Pfam cross-references read. Secondary-structure features were partially displayed but are not used. |
| source-5 | source:ols:GO0090599-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0090599 | context_only | Complete native OLS identity, definition, namespace, obsolescence state and annotation read. Ontology scope is used for identity, not independent experimental support. |
| source-6 | source:ols:GO0004339-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004339 | context_only | Complete native OLS identity, definition, namespace, obsolescence state and annotation read. Ontology scope is used for identity, not independent experimental support. |
| source-7 | source:interpro:IPR052720-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR052720/ | context_only | Complete native entry metadata inspected. Family identity is retained as candidate context; its descriptive text is explicitly LLM-generated and unchecked, so it is not scientific support. |
| source-8 | source:web:aglu-ojima2012-publisher-extraction; https://journals.asm.org/doi/10.1128/aem.07514-11 | supports | Three actual publisher-text tool responses, covering all scientific text at lines74–301, including Introduction, Methods, Results, Discussion, three tables and six figure captions. Native JATS returned500; no original HTML/PDF bytes, figure pixels, supplement or raw measurements acquired. |
| source-9 | source:uniprot:H3K096-json; https://rest.uniprot.org/uniprotkb/H3K096.json | context_only | Native identity/status,entry/sequence versions,protein existence,taxon,gene,full sequence,all comments/features/references and selected EMBL/PDB/GO/InterPro/Pfam cross-references read. Native response has no Proteomes cross-reference; the experimental-structure route remains to be validated with selected citation evidence. |
| source-10 | doi:10.1107/s139900471500721x; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A26057678+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native core bibliographic response and abstract read; no full text, figures, supplementary information or raw crystallographic files inspected. Primary abstract establishes the published structural study and distinguishes apo/intermediate from E271Q/D202N constructs. Native UniProt links the same primary citation to experimental PDB entries. |
| source-11 | source:ols:CHEBI17306-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17306 | context_only | Native active term identity, definition, charge, formula, synonyms, available structural descriptors and cross-references read. Database identity supports the participant label only; primary enzyme experiments supply causal roles. |
| source-12 | source:ols:CHEBI17634-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17634 | context_only | Native active term identity, definition, charge, formula, synonyms, available structural descriptors and cross-references read. Database identity supports the participant label only; primary enzyme experiments supply causal roles. |
| source-13 | source:ols:CHEBI29103-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29103 | context_only | Native active term identity, definition, charge, formula, synonyms, available structural descriptors and cross-references read. Database identity supports the participant label only; primary enzyme experiments supply causal roles. |
| source-14 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water identity, definition, H2O formula, zero formal charge and full InChI read. Water is the chemically inferred input for maltose hydrolysis, not independently measured consumption in the HaG glucose assay. The original provider retrieval timestamp remains unknown. |
| source-15 | source:web:aglu-rcsb3wy1-extraction; https://www.rcsb.org/structure/3WY1 | context_only | RCSB entry identity, experimental method, resolution, source organism, expression host, no-mutation declaration, polymer length, native UniProt link, primary citation/abstract and ligand metadata read. Coordinates, figure pixels, validation report and sequence-alignment details were not inspected. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off, paid research, agents, PRs, merges or status promotion.
- Ojima2012 was inspected as publisher-text extractions covering scientific lines74–301, all Methods/Results/Discussion, tables and captions. Native JATS returned500. Original HTML/PDF, figure pixels, supplementary files and raw measurements were not acquired.
- The native HaG preparation comes from sonicated H11 cells grown37C for24h in mixed soluble-starch/peptone/yeast medium with3.5%NaCl. Standard maltose assay:0.2%substrate,40mM HEPES-NaOH,pH7,30C,10min; glucose oxidase/peroxidase readout. The specificity panel uses4mM substrate and7.2microgram/mL enzyme. These conditions are not transferred to the separate long-incubation transglucosylation applications.
- Hydrolytic water and two-glucose stoichiometry are interpreted chemistry, whereas released glucose is measured. Initial retention follows enzyme-class context, not direct anomer measurement in the maltose assay. The reducing-end glucose, initial nonreducing-end product and later mutarotation are distinct. The graph does not assert a complete cellular carbon or energy budget.
- Potassium at10mM KCl yields601% of the no-added-salt activity. Activation is nonessential and conditional. Kinetic fits assume rapid equilibration and do not locate an ion-binding site. Figures2/3 report at least two measurements with&lt;5%SD, not explicitly independent cultures. Table1 relative percentages do not all agree with printed rates; Figure4 has a normalization wording inconsistency and thermal-stability claims include data-not-shown. These are retained without silent reconciliation or new thermal claims.
- H11/NBRC108813 remains an unnamed Halomonas strain; similarity to named species does not establish species identity. Its physiological panel is negative for glucose/maltose utilization and starch hydrolysis, despite enzyme recovery from mixed starch-containing medium. Induction by derivatives, native glucosylglycerol synthesis and osmotic benefit remain hypotheses.
- H3K096 is UNREVIEWED entry53/sequence1,538residues,NCBITaxon1076127,with protein-level evidence and no Proteomes cross-reference. Published N-terminal/internal peptides match, and the native entry cites AB663683/BAL49684.1 and the primary2012 study. Two ENA requests timed out; no independent full deposited-sequence comparison or experimental-stock authentication is claimed. Native calculated mass61116Da differs from the paper theoretical61139Da.
- Native UniProt links PDB3WY1 to primaryPMID26057678/DOI10.1107/S139900471500721X. RCSB confirms X-ray2.15A, E.coli BL21(DE3) expression, no declared mutations and538-residue chainsA/B; not all deposited residues are modeled. This is distinct from native purified H11 enzyme and the2015 E271Q/D202N mutant structures. Coordinates, validation report, figure pixels and full2015 paper were not inspected. The primary abstract supplies structural citation context, without adopting residue-level mechanistic conclusions. Structural Mg does not imply Mg activation.
- SusB was examined and excluded from this retaining graph. Brown2024 supplies published purified-enzyme/growth evidence, but G8JZS4 natively denotes an EC3.2.1.3 glucoamylase with beta-glucose release; GO0004339 explicitly is not a child of GO0090599. IPR052720 is broadGH97 and its description is marked LLM-generated/unchecked, so it is not experimental mechanism support. Older Kitamura2008 full-text/PDF routes failed. This is a candidate-specific identity decision, not a universal exclusion of GH97 retaining enzymes.
- Park2025 API ZYM supports the retained F.corallicola canonical example; Zhang2025 supports M.weihaiensis SDUM041083T. The panels do not identify their proteins or initial product anomers, nor specify separate alpha-glucosidase reaction conditions or replication. Culture conditions are not substituted for those missing assay details. Native articles have unrelated nitrate/growth/lipase inconsistencies; those are not new graph claims.
- Fifteen selected source objects and immutable library records verify; all current receipts remain pending, not confirmed sharing. Failed gets and empty catalog results do not prove remote absence. Water provider acquisition time remains unknown rather than being replaced by an import timestamp. Existing CBORG budget failures and Elsevier429 were respected.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T011723Z-alpha-glucosidase-hag-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Alpha-glucosidase: HaG chemistry, potassium activation and protein identity'
started_at: '2026-12-13T00:23:30Z'
finished_at: '2026-12-13T01:17:23Z'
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
summary: Assess the representative retaining HaG hydrolysis graph and conditional
  potassium effect, exact protein-reference route, assay chemistry and source boundaries,
  while preserving separate API ZYM phenotype evidence.
source:
  git_revision: 9cdddb9d8a1d0e8683e446c73364d1e53f2c309e
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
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
    sha256: c30c95fe758bf6d81d0998f5a21c25325d1aab88157e799ddfcd48edce0dd97c
    role: context
  - path: app/dashboard/priority.json
    sha256: 5600546a44e9ff4c11d45c33064ca5f1bc0dbad59f473bfeb527259d525e9b4a
    role: context
  - path: app/discussions/data.js
    sha256: 66ff41e4db4e4681860992227420f680894457a450ca8e06600823f4b10768f2
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/alpha_glucosidase_activity.yaml
    sha256: 224643eb4791431fc4d72933e470cafbd03fbb25dbb3f5fc89505ca47e11c9fa
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/alpha_glucosidase_activity/2026-12-13T005610Z-codex-a77b88.yaml
    sha256: 8f61ff834c8e4057cad8f83d40c2b9b659605b1aa90062d536516d09b8802e9a
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: a213277523e5809c0db76da83543fbb50a9c7a57e2e8936c63539ccffdcf563a
    role: context
  - path: pages/category/physiology.html
    sha256: e014d76e94288ca8ddd17a393d11e64b9c1321326dc4989d31b0cc758fef759d
    role: context
  - path: pages/data/traits.json
    sha256: c7bec4d4d3d9210f816c2e7d7fd1a1b5b4e70ffaca6a507b61f451da26c9fe11
    role: context
  - path: pages/traits/physiology/alpha_glucosidase_activity.html
    sha256: b71cf255c0cf603204e6a13f52aeb47d26d2d47deb76735e67e3ee56cdbc43b2
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: c92a4fd53b4235e372f99c197509087ba1b760deb6d701d9ef2a4aff24b09880
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 93724e7c69257a28464afdd34bd5b2eb7add02384cd4bdb8b7b188ab549f9cef
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a1c35dad28ad2c7ec51c3cd5394e5174960872f7900c46f231b168483e2ee151
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 0331a97266437e3d5a7a9a45953c6babafe2a70a1c16e8b1f6d343f868f3a23a
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 1c45e115fd649c32207cdcdbf786c15ba9fa805f0d95f63bd7cc5a459a5bf74d
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 44b6f6c9deda0c0ddea6d6fe5bda06e695e3295a6cb21f0b020d291ca20679f4
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f59f838f73266ca74be9ccbe2176ae199de2315c87028ed75a17dfbd55e3a242
    role: context
  - path: research/alpha_glucosidase_activity-causal-research-2026-12-13.md
    sha256: 167b00f95bbe9c787bb9aeb2429976c0ae5d1d6ef999c4760da56855e6242e17
    role: context
  - path: research/alpha_glucosidase_activity-causal-sources-2026-12-13.json
    sha256: 5af2332773b240c544f72a1429aea6d1e3a022a9a037ad778203133d435e8d31
    role: context
  - path: research/traits/metabolism/starch_degradation-deep-research-falcon.md
    sha256: 70705c733a038b6e150573486f7fbbed05182f5b6fc256100aadf890a7160ef5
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
- target_id: traitmech:000145
  path: data/traits/physiology/alpha_glucosidase_activity.yaml
  label: alpha-glucosidase activity
  kind: maintained
  ownership_note: Guarded curation of one physiology record; definition, identifier,
    parent, canonical example and PROPOSED status retained.
scope:
  description: Complete record, all seven nodes and six edges, source evidence, protein
    example, discussions, history and affected generated products.
  selection: One complete microbial enzyme-activity record with a representative mechanism;
    no whole-family or whole-corpus completion claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000145
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged from the initial inventory.
  - target: SusB/GH97 candidate mechanism
    reason: Inspected native G8JZS4/GO0004339 scope differs from the selected retaining
      function; it is not forced into this graph.
  - target: Uninspected source material
    reason: Original figure pixels, supplementary files, raw measurements, full2015
      structural paper, coordinates and failed ENA deposited-sequence retrieval remain
      outside the assessment.
  - target: Other alpha-glucosidases and parent phenotype graph
    reason: No assignment of HaG to the API ZYM taxa, whole-family universality or
      independent reassessment of the parent mechanism.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000145
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000145
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000145
  command: uv run --offline python .temp/causal-20261210/inspect_aglu_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; unrelated protein uses, mapping owners
    and ontology lock remain unchanged.
  target_ids:
  - traitmech:000145
  command: uv run --offline python .temp/causal-20261210/verify_aglu_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fifteen source objects and thirteen exact excerpts verify. RCSB construct
    provenance supplements the unchanged validated draft; library publication remains
    pending.
  target_ids:
  - traitmech:000145
  command: uv run --offline python .temp/causal-20261210/extend_aglu_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Maintained graph, predicate, snippet, anchor, schema and grounding checks
    passed.
  target_ids:
  - traitmech:000145
  command: uv run --offline python .temp/causal-20261210/check_aglu_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: H3K096 accession, taxon, status, versions and protein-level experimental-structure/citation
    links passed.
  target_ids:
  - traitmech:000145
  command: uv run --offline python .temp/causal-20261210/run_aglu_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/mbio.01506-24
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11633381/fullTextXML
  accessed_at: '2026-12-13T00:28:11.952651Z'
  support: context_only
  summary: Native JATS identity/license, abstract, Introduction/Figure1/Table1, Results2.5–2.7/Figures6–7/Table4,
    complete Discussion/Figure9, Methods4.1–4.3,4.6–4.7,4.10 and references38–41 read.
    Other Results/Methods, figure pixels, supplementary files and raw data not inspected.
  snapshot_sha256: a685419972310a32bf31d00443fa1b736405d9468020fa16e37515993297f881
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1371/journal.pone.0322500
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12080928/fullTextXML
  accessed_at: '2026-12-13T00:35:04.452879Z'
  support: supports
  summary: Native JATS identifiers/license and full Methods isolation/culture and
    phenotype sections, Results phenotype section, and Flexibacterium corallicola
    species description read. Other taxonomic/genomic analyses, figures and supplements
    not assessed.
  snapshot_sha256: 6ff0e76f0372d8077ca01f48d15f829e476cf10a3d5edbe7c5b2d01527d2f691
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.3390/microorganisms13092005
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12472934/fullTextXML
  accessed_at: '2026-12-13T00:35:04.768180Z'
  support: supports
  summary: Native JATS identifiers/license; Methods2.1/2.5; Results3.1/Table1 and
    complete species description3.8 read. Other genomic sections, figures and supplements
    not assessed.
  snapshot_sha256: 2928138efcbad75c558e67a53d82a3c0d48c87c190ffd6ab394d1f36e528436c
- evidence_id: source-4
  kind: database
  reference: source:uniprot:G8JZS4-json
  locator: https://rest.uniprot.org/uniprotkb/G8JZS4.json
  accessed_at: '2026-12-13T00:35:05.131032Z'
  support: context_only
  summary: Native accession/status/version, organism, gene, full sequence, comments,
    catalytic/cofactor/mutagenesis features, references, and selected EMBL/PDB/Proteomes/GO/InterPro/Pfam
    cross-references read. Secondary-structure features were partially displayed but
    are not used.
  snapshot_sha256: 4f28260f2299adbdebd888700261080cc3185ea8979d1bcc861080ca3effe811
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0090599-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0090599
  accessed_at: '2026-12-13T00:35:05.447109Z'
  support: context_only
  summary: Complete native OLS identity, definition, namespace, obsolescence state
    and annotation read. Ontology scope is used for identity, not independent experimental
    support.
  snapshot_sha256: e05ae2e692a1df0919fabfda38dd78d2d7eb2ac31b7e602c91f6434bcded3a34
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0004339-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004339
  accessed_at: '2026-12-13T00:35:05.782337Z'
  support: context_only
  summary: Complete native OLS identity, definition, namespace, obsolescence state
    and annotation read. Ontology scope is used for identity, not independent experimental
    support.
  snapshot_sha256: 1b2ae68b7888236636fa819aaaedbf4f7f29307a8838bd26e5e4e19cb7d56cdc
- evidence_id: source-7
  kind: database
  reference: source:interpro:IPR052720-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR052720/
  accessed_at: '2026-12-13T00:35:06.095373Z'
  support: context_only
  summary: Complete native entry metadata inspected. Family identity is retained as
    candidate context; its descriptive text is explicitly LLM-generated and unchecked,
    so it is not scientific support.
  snapshot_sha256: c27f03aef09a05418348ec23ee3d27f0ba712a299edb8cde3a1b45bf79ac19a7
- evidence_id: source-8
  kind: primary_source
  reference: source:web:aglu-ojima2012-publisher-extraction
  locator: https://journals.asm.org/doi/10.1128/aem.07514-11
  accessed_at: '2026-12-13T00:38:58.494394Z'
  support: supports
  summary: Three actual publisher-text tool responses, covering all scientific text
    at lines74–301, including Introduction, Methods, Results, Discussion, three tables
    and six figure captions. Native JATS returned500; no original HTML/PDF bytes,
    figure pixels, supplement or raw measurements acquired.
  snapshot_sha256: b8dc46fe1d95f4c96842b650cd7c0c883af2ea3cb4c186182c51c194acd9a7ec
- evidence_id: source-9
  kind: database
  reference: source:uniprot:H3K096-json
  locator: https://rest.uniprot.org/uniprotkb/H3K096.json
  accessed_at: '2026-12-13T00:38:59.118453Z'
  support: context_only
  summary: Native identity/status,entry/sequence versions,protein existence,taxon,gene,full
    sequence,all comments/features/references and selected EMBL/PDB/GO/InterPro/Pfam
    cross-references read. Native response has no Proteomes cross-reference; the experimental-structure
    route remains to be validated with selected citation evidence.
  snapshot_sha256: 8a3097ad4cde9d37417ca9c85f761af0778dae1498a8d0eed7dd3f5c133ed4fc
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1107/s139900471500721x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A26057678+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T00:45:26.278288Z'
  support: supports
  summary: Complete native core bibliographic response and abstract read; no full
    text, figures, supplementary information or raw crystallographic files inspected.
    Primary abstract establishes the published structural study and distinguishes
    apo/intermediate from E271Q/D202N constructs. Native UniProt links the same primary
    citation to experimental PDB entries.
  snapshot_sha256: e92d6d29f604f1e5dd06b3f306403cd613282b81e24aa4a4ffd7301d71f63a3f
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI17306-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17306
  accessed_at: '2026-12-13T00:45:26.581524Z'
  support: context_only
  summary: Native active term identity, definition, charge, formula, synonyms, available
    structural descriptors and cross-references read. Database identity supports the
    participant label only; primary enzyme experiments supply causal roles.
  snapshot_sha256: 2c68879ceeccc420bce94c246e55f1b302d5a6e0e9e892dd0762f99ce2cb6fa6
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI17634-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17634
  accessed_at: '2026-12-13T00:45:26.929254Z'
  support: context_only
  summary: Native active term identity, definition, charge, formula, synonyms, available
    structural descriptors and cross-references read. Database identity supports the
    participant label only; primary enzyme experiments supply causal roles.
  snapshot_sha256: a557836e39f28a1be2a6105b65ff759776a5c90d3f247e09e87812f39e310d8d
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI29103-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29103
  accessed_at: '2026-12-13T00:45:27.232379Z'
  support: context_only
  summary: Native active term identity, definition, charge, formula, synonyms, available
    structural descriptors and cross-references read. Database identity supports the
    participant label only; primary enzyme experiments supply causal roles.
  snapshot_sha256: da9038e4d76f3ba5261b417983088bd52076bbbc866f482a98f6484faea83df0
- evidence_id: source-14
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T00:46:16.882870Z'
  support: context_only
  summary: Native water identity, definition, H2O formula, zero formal charge and
    full InChI read. Water is the chemically inferred input for maltose hydrolysis,
    not independently measured consumption in the HaG glucose assay. The original
    provider retrieval timestamp remains unknown.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-15
  kind: database
  reference: source:web:aglu-rcsb3wy1-extraction
  locator: https://www.rcsb.org/structure/3WY1
  accessed_at: '2026-12-13T00:52:51.137054Z'
  support: context_only
  summary: RCSB entry identity, experimental method, resolution, source organism,
    expression host, no-mutation declaration, polymer length, native UniProt link,
    primary citation/abstract and ligand metadata read. Coordinates, figure pixels,
    validation report and sequence-alignment details were not inspected.
  snapshot_sha256: 04c3c17756b4ed6162f1b4c5a2696ea82b14e4cac6580b5ea3216d0f8d065d2b
assessments:
- assessment_id: identity
  area: identity
  topic: Organism phenotype and retained hierarchy
  outcome: supported
  summary: The complete record denotes enzyme production/activity, retains its PROPOSED
    identifier, phenotype parent and F.corallicola canonical example. Primary API
    ZYM observations support the definition without resolving a protein or product
    anomer. GO0090599 is a molecular function rather than an equivalent organism-phenotype
    xref.
  target_ids:
  - traitmech:000145
  evidence_ids:
  - source-2
  - source-3
  - source-5
- assessment_id: catalysis
  area: graph
  topic: Native enzyme, assayed function and phenotype
  outcome: supported
  summary: Nodes aglu_hag_enzyme/aglu_catalytic_function/aglu_activity_phenotype and
    edges0/5 connect native H11 enzyme purification, maltose activity and organism
    production. HaG is reviewed label-only because broad GH13/domain identifiers do
    not exactly denote it. H11 activity is representative, not a protein assignment
    to the independent API ZYM taxa.
  target_ids:
  - traitmech:000145
  evidence_ids:
  - source-8
  - source-9
  - source-5
- assessment_id: chemistry
  area: graph
  topic: Maltose hydrolysis and glucose readout
  outcome: supported
  summary: Edges1–3 identify supplied maltose, inferred hydrolytic water and measured
    glucose. One maltose plus one water yields two neutral D-glucose molecules; graph
    notes encode multiplicity. Initial retention at the cleaved linkage is enzyme-class
    interpretation, distinct from unmeasured initial anomers, the substrate reducing
    end and later equilibration. Chemical identities are exact at the declared class
    level.
  target_ids:
  - traitmech:000145
  evidence_ids:
  - source-8
  - source-5
  - source-11
  - source-14
  - source-12
- assessment_id: activation
  area: graph
  topic: Conditional potassium enhancement
  outcome: supported
  summary: Edge4 identifies K+ as a nonessential positive influence under the tested
    conditions, supplied as KCl. Table2 reports601% activity at10mM. Concentration-dependent
    fits support enhancement without proving a binding site or universal requirement.
    At least two measurements with<5%SD does not establish independent cultures. Structural
    Mg binding is not evidence of Mg activation.
  target_ids:
  - traitmech:000145
  evidence_ids:
  - source-8
  - source-13
  - source-9
- assessment_id: protein-identity
  area: grounding
  topic: Native reference and experimental construct
  outcome: supported
  summary: H3K096 entry53/sequence1 is an unreviewed538-residue H11 reference with
    protein-level evidence. Published peptides match; AB663683/BAL49684.1 is a native
    citation link, with no independent full ENA sequence comparison. Native UniProt
    ties experimental PDB3WY1 to the same primary2015 citation. RCSB verifies source
    organism, E.coli BL21(DE3) expression, no declared mutation and2.15A diffraction.
    Native assay enzyme, recombinant structural protein and mutant structures remain
    distinct; not every deposited residue is modeled.
  target_ids:
  - traitmech:000145
  evidence_ids:
  - source-9
  - source-8
  - source-10
  - source-15
- assessment_id: candidate-exclusion
  area: grounding
  topic: Retaining versus inverting glucosidase scope
  outcome: supported
  summary: Brown2024 was assessed as a candidate lead. Native G8JZS4 denotes EC3.2.1.3
    beta-glucose release; GO0004339 explicitly differs from retaining GO0090599. Broad
    IPR052720 and its unchecked LLM description do not justify forcing SusB into this
    graph. This excludes the selected candidate, not every GH97 member. Growth, transport,
    acarbose and oligomer-rescue interpretations were not imported.
  target_ids:
  - traitmech:000145
  evidence_ids:
  - source-1
  - source-4
  - source-6
  - source-5
  - source-7
- assessment_id: scope-and-gaps
  area: completeness
  topic: Assays, native role and structural access
  outcome: supported
  summary: All six represented relationships have bounded support. Native substrate/induction/growth
    benefit, osmoprotection and atomic mechanism remain open. Mixed starch culture
    does not establish sole-carbon growth; H11 physiology is negative for sugar utilization
    and starch hydrolysis. API panels support separate phenotype occurrences. Primary2012
    table/caption inconsistencies and abstract-only2015 access are retained; no residue-level
    or ion-site edge is added.
  target_ids:
  - traitmech:000145
  evidence_ids:
  - source-8
  - source-2
  - source-3
  - source-10
- assessment_id: provenance
  area: provenance
  topic: Guarded write and exact-source validation
  outcome: supported
  summary: Fifteen distinct source objects and immutable library records verify, with
    thirteen exact evidence occurrences. The guarded event, append-only history, maintained
    regeneration, live protein audit, rendered-product checks and exact committed-source
    QC passed. Candidate sources and failed access attempts remain explicit. Drive
    publication is pending; no paid research, independent sign-off or status promotion
    is implied.
  target_ids:
  - traitmech:000145
  evidence_ids:
  - source-8
  - source-9
  - source-15
  - source-2
  - source-3
findings: []
actions: []
links:
- research/alpha_glucosidase_activity-causal-sources-2026-12-13.json
- research/alpha_glucosidase_activity-causal-research-2026-12-13.md
- history/records/alpha_glucosidase_activity/2026-12-13T005610Z-codex-a77b88.yaml
limitations:
- Author self-review; no independent or human scientific sign-off, paid research,
  agents, PRs, merges or status promotion.
- Ojima2012 was inspected as publisher-text extractions covering scientific lines74–301,
  all Methods/Results/Discussion, tables and captions. Native JATS returned500. Original
  HTML/PDF, figure pixels, supplementary files and raw measurements were not acquired.
- The native HaG preparation comes from sonicated H11 cells grown37C for24h in mixed
  soluble-starch/peptone/yeast medium with3.5%NaCl. Standard maltose assay:0.2%substrate,40mM
  HEPES-NaOH,pH7,30C,10min; glucose oxidase/peroxidase readout. The specificity panel
  uses4mM substrate and7.2microgram/mL enzyme. These conditions are not transferred
  to the separate long-incubation transglucosylation applications.
- Hydrolytic water and two-glucose stoichiometry are interpreted chemistry, whereas
  released glucose is measured. Initial retention follows enzyme-class context, not
  direct anomer measurement in the maltose assay. The reducing-end glucose, initial
  nonreducing-end product and later mutarotation are distinct. The graph does not
  assert a complete cellular carbon or energy budget.
- Potassium at10mM KCl yields601% of the no-added-salt activity. Activation is nonessential
  and conditional. Kinetic fits assume rapid equilibration and do not locate an ion-binding
  site. Figures2/3 report at least two measurements with<5%SD, not explicitly independent
  cultures. Table1 relative percentages do not all agree with printed rates; Figure4
  has a normalization wording inconsistency and thermal-stability claims include data-not-shown.
  These are retained without silent reconciliation or new thermal claims.
- H11/NBRC108813 remains an unnamed Halomonas strain; similarity to named species
  does not establish species identity. Its physiological panel is negative for glucose/maltose
  utilization and starch hydrolysis, despite enzyme recovery from mixed starch-containing
  medium. Induction by derivatives, native glucosylglycerol synthesis and osmotic
  benefit remain hypotheses.
- H3K096 is UNREVIEWED entry53/sequence1,538residues,NCBITaxon1076127,with protein-level
  evidence and no Proteomes cross-reference. Published N-terminal/internal peptides
  match, and the native entry cites AB663683/BAL49684.1 and the primary2012 study.
  Two ENA requests timed out; no independent full deposited-sequence comparison or
  experimental-stock authentication is claimed. Native calculated mass61116Da differs
  from the paper theoretical61139Da.
- Native UniProt links PDB3WY1 to primaryPMID26057678/DOI10.1107/S139900471500721X.
  RCSB confirms X-ray2.15A, E.coli BL21(DE3) expression, no declared mutations and538-residue
  chainsA/B; not all deposited residues are modeled. This is distinct from native
  purified H11 enzyme and the2015 E271Q/D202N mutant structures. Coordinates, validation
  report, figure pixels and full2015 paper were not inspected. The primary abstract
  supplies structural citation context, without adopting residue-level mechanistic
  conclusions. Structural Mg does not imply Mg activation.
- SusB was examined and excluded from this retaining graph. Brown2024 supplies published
  purified-enzyme/growth evidence, but G8JZS4 natively denotes an EC3.2.1.3 glucoamylase
  with beta-glucose release; GO0004339 explicitly is not a child of GO0090599. IPR052720
  is broadGH97 and its description is marked LLM-generated/unchecked, so it is not
  experimental mechanism support. Older Kitamura2008 full-text/PDF routes failed.
  This is a candidate-specific identity decision, not a universal exclusion of GH97
  retaining enzymes.
- Park2025 API ZYM supports the retained F.corallicola canonical example; Zhang2025
  supports M.weihaiensis SDUM041083T. The panels do not identify their proteins or
  initial product anomers, nor specify separate alpha-glucosidase reaction conditions
  or replication. Culture conditions are not substituted for those missing assay details.
  Native articles have unrelated nitrate/growth/lipase inconsistencies; those are
  not new graph claims.
- Fifteen selected source objects and immutable library records verify; all current
  receipts remain pending, not confirmed sharing. Failed gets and empty catalog results
  do not prove remote absence. Water provider acquisition time remains unknown rather
  than being replaced by an import timestamp. Existing CBORG budget failures and Elsevier429
  were respected.
tags:
- microbiology
- alpha-glucosidase
- hag
- protein-identity
- assay-scope
```
